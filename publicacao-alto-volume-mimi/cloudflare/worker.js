// Fila espaçada Instagram — MAISON de MiMi (Cloudflare Worker + D1 + Cron)
// Secrets (wrangler secret put): IG_ACCESS_TOKEN. Vars: IG_USER_ID, DRY_RUN,
// ALLOW_PUBLISH, DAILY_BUDGET, STORY_DAILY_BUDGET. Padrão seguro: DRY_RUN=1.
// Mídia: URL HTTPS pública (R2 com domínio público ou storage equivalente).
// Revisão 27/12/2026: quota_total-reserva, polling 10s/20s + backoff,
// creation_id/children persistidos (retry reusa, nunca recria), espaçamento
// 35 min, stories em orçamento separado, rate limit para sem retry,
// publish incerto bloqueia até conferir o feed.
const GRAPH = "https://graph.facebook.com/v21.0";
const MIN_INTERVAL_S = 2100; // 35 min

class ApiError extends Error {
  constructor(status, e) {
    super(`Graph HTTP ${status} code=${e.code} subcode=${e.error_subcode} fbtrace_id=${e.fbtrace_id}: ${e.message || ""}`);
    this.status = status; this.code = e.code; this.subcode = e.error_subcode;
    this.fbtrace_id = e.fbtrace_id;
  }
  get rateLimited() { return this.status === 429 || this.code === 4 || this.code === 32; }
}

async function graph(env, method, path, params) {
  const body = new URLSearchParams({ ...params, access_token: env.IG_ACCESS_TOKEN });
  const url = method === "GET" ? `${GRAPH}/${path}?${body}` : `${GRAPH}/${path}`;
  const r = await fetch(url, method === "GET" ? {} : { method, body });
  const json = await r.json().catch(() => ({}));
  if (!r.ok) throw new ApiError(r.status, json.error || {});
  return json;
}
const sleep = (ms) => new Promise((res) => setTimeout(res, ms));

async function waitFinished(env, id, kind = "image") {
  await sleep(kind === "video" || kind === "reel" ? 20000 : 10000); // antes da 1ª consulta
  let delay = 5000;
  for (let i = 0; i < 15; i++) {
    const r = await graph(env, "GET", id, { fields: "status_code,status" });
    if (r.status_code === "FINISHED") return;
    if (["ERROR", "EXPIRED"].includes(r.status_code)) throw new Error(`contêiner ${id}: ${r.status_code}`);
    await sleep(delay);
    delay = Math.min(delay * 2, 30000);
  }
  throw new Error(`contêiner ${id} não ficou FINISHED; creation_id salvo, retry reusa`);
}
function https(url) {
  const u = new URL(url);
  if (u.protocol !== "https:") throw new Error(`URL precisa ser HTTPS pública: ${url}`);
  return url;
}

// Contêiner com persistência: salva creation_id no D1 antes do polling;
// retry reusa o salvo (filhos de carrossel em children_json).
async function container(env, item, role, params, kind = "image") {
  const children = JSON.parse(item.children_json || "[]");
  let cid = role === "main" ? item.creation_id : children[Number(role.split("-")[1])];
  if (!cid) {
    const r = await graph(env, "POST", `${env.IG_USER_ID}/media`, params);
    if (!r.id) throw new Error("sem creation id");
    cid = r.id;
    if (role === "main") {
      item.creation_id = cid;
      await env.DB.prepare("UPDATE queue SET creation_id=? WHERE id=?").bind(cid, item.id).run();
    } else {
      children[Number(role.split("-")[1])] = cid;
      item.children_json = JSON.stringify(children);
      await env.DB.prepare("UPDATE queue SET children_json=? WHERE id=?")
        .bind(item.children_json, item.id).run();
    }
  }
  await waitFinished(env, cid, kind);
  return cid;
}

async function build(env, item) {
  const media = JSON.parse(item.media_json || "[]");
  if (item.type === "image")
    return container(env, item, "main", { image_url: https(item.url), caption: item.caption || "" });
  if (item.type === "story") {
    const isVideo = /\.(mp4|mov)(\?|$)/i.test(item.url);
    const key = isVideo ? "video_url" : "image_url";
    return container(env, item, "main", { media_type: "STORIES", [key]: https(item.url) },
                     isVideo ? "video" : "image");
  }
  if (item.type === "reel") {
    const p = { media_type: "REELS", video_url: https(item.url), caption: item.caption || "", share_to_feed: "true" };
    if (item.cover_url) p.cover_url = https(item.cover_url);
    return container(env, item, "main", p, "reel");
  }
  if (item.type === "carousel") {
    if (media.length < 2 || media.length > 10) throw new Error("carrossel: 2–10 mídias");
    const children = [];
    for (let i = 0; i < media.length; i++) {
      const m = media[i];
      const p = { is_carousel_item: "true", [m.kind === "video" ? "video_url" : "image_url"]: https(m.url) };
      if (m.kind === "video") p.media_type = "VIDEO";
      children.push(await container(env, item, `child-${i}`, p, m.kind));
    }
    return container(env, item, "main",
      { media_type: "CAROUSEL", children: children.join(","), caption: item.caption || "" });
  }
  throw new Error(`type inválido: ${item.type}`);
}

export async function runOnce(env) {
  const budget = Math.min(48, Math.max(1, Number(env.DAILY_BUDGET || 12)));
  const storyBudget = Math.min(48, Math.max(1, Number(env.STORY_DAILY_BUDGET || 12)));
  const reserve = Math.max(0, Number(env.QUOTA_RESERVE ?? 2));
  const live = env.DRY_RUN === "0" && env.ALLOW_PUBLISH === "1";
  const item = await env.DB.prepare(
    "SELECT * FROM queue WHERE status='pending' AND run_after<=unixepoch() ORDER BY run_after,id LIMIT 1").first();
  if (!item) return { status: "empty" };
  const story = item.type === "story";
  const rota = story ? "type='story'" : "type<>'story'";
  const recent = await env.DB.prepare(
    `SELECT COUNT(*) n, MAX(published_at) last FROM queue
     WHERE status='published' AND ${rota} AND published_at>unixepoch()-86400`).first();
  const itemBudget = story ? storyBudget : budget;
  if (recent.n >= itemBudget)
    return { status: "waiting-budget-24h", id: item.id, used: recent.n, budget: itemBudget };
  if (recent.last) {
    const wait = MIN_INTERVAL_S - (Math.floor(Date.now() / 1000) - recent.last);
    if (wait > 0) return { status: "waiting-spacing", id: item.id, wait_s: wait };
  }
  if (!live) return { status: "dry-run-ok", id: item.id, used: recent.n, budget: itemBudget };
  if (!env.IG_USER_ID || !env.IG_ACCESS_TOKEN) throw new Error("IG_USER_ID/secret IG_ACCESS_TOKEN ausentes");
  try {
    if (!story || env.STORY_COUNTS_QUOTA === "1") {
      const quota = await graph(env, "GET", `${env.IG_USER_ID}/content_publishing_limit`,
                                { fields: "config,quota_usage" });
      const usage = Number(quota.data?.[0]?.quota_usage ?? 0);
      const total = quota.data?.[0]?.config?.quota_total;
      const limite = typeof total === "number" ? Math.min(budget, Math.max(0, total - reserve)) : budget;
      if (usage >= limite)
        return { status: "waiting-official-quota", id: item.id, usage, quota_total: total ?? null, limite_efetivo: limite };
    }
  } catch (e) {
    if (e instanceof ApiError && e.rateLimited)
      return { status: "waiting-rate-limit", id: item.id, code: e.code, fbtrace_id: e.fbtrace_id };
    throw e;
  }
  // Reserva atômica anti-duplicidade antes de publicar.
  const claim = await env.DB.prepare(
    "UPDATE queue SET status='publishing' WHERE id=? AND status='pending'").bind(item.id).run();
  if (!claim.meta.changes) return { status: "skipped-duplicate", id: item.id };
  let creationId = item.creation_id || null;
  try {
    creationId = await build(env, item);
    let pub;
    try {
      pub = await graph(env, "POST", `${env.IG_USER_ID}/media_publish`, { creation_id: creationId });
    } catch (e) {
      if (e instanceof ApiError) throw e;              // erro definido: retry reusa creation_id
      await env.DB.prepare("UPDATE queue SET status='uncertain',error=? WHERE id=?")
        .bind(String(e.message), item.id).run();       // rede caiu: pode ter publicado
      return { status: "uncertain", id: item.id, creation_id: creationId,
               acao: "conferir feed/POSTADOS antes de repetir" };
    }
    if (!pub.id) {
      await env.DB.prepare("UPDATE queue SET status='uncertain' WHERE id=?").bind(item.id).run();
      return { status: "uncertain", id: item.id, creation_id: creationId };
    }
    await env.DB.prepare("UPDATE queue SET status='published',media_id=?,published_at=unixepoch() WHERE id=?")
      .bind(pub.id, item.id).run();
    return { status: "published", id: item.id, media_id: pub.id, creation_id: creationId };
  } catch (e) {
    if (e instanceof ApiError && e.rateLimited) {
      // Zero retry no slot: volta p/ pending daqui a 1h, creation_id preservado.
      await env.DB.prepare(
        "UPDATE queue SET status='pending',run_after=unixepoch()+3600,error=? WHERE id=?")
        .bind(String(e.message), item.id).run();
      return { status: "waiting-rate-limit", id: item.id, code: e.code,
               error_subcode: e.subcode, fbtrace_id: e.fbtrace_id, creation_id: creationId };
    }
    // Erro definido: pending de novo (retry reusa creation_id salvo), com teto de tentativas.
    const attempts = (item.attempts || 0) + 1;
    const status = attempts >= 3 ? "error" : "pending";
    await env.DB.prepare(
      "UPDATE queue SET status=?,attempts=?,run_after=unixepoch()+3600,error=? WHERE id=?")
      .bind(status, attempts, String(e.message), item.id).run();
    return { status, id: item.id, attempts, creation_id: creationId, error: String(e.message) };
  }
}

export default {
  async scheduled(_event, env, ctx) { ctx.waitUntil(runOnce(env)); },
  async fetch(_req, env) { return Response.json(await runOnce(env)); }, // proteja/retire em produção
};
