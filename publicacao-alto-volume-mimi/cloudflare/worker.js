// Fila espaçada Instagram — MAISON de MiMi (Cloudflare Worker + D1 + Cron)
// Secrets (wrangler secret put): IG_ACCESS_TOKEN. Vars: IG_USER_ID, DRY_RUN,
// ALLOW_PUBLISH, DAILY_BUDGET. Padrão seguro: DRY_RUN=1 (não publica).
// Mídia: URL HTTPS pública (R2 com domínio público ou storage equivalente).
const GRAPH = "https://graph.facebook.com/v21.0";

async function graph(env, method, path, params) {
  const body = new URLSearchParams({ ...params, access_token: env.IG_ACCESS_TOKEN });
  const url = method === "GET" ? `${GRAPH}/${path}?${body}` : `${GRAPH}/${path}`;
  const r = await fetch(url, method === "GET" ? {} : { method, body });
  const json = await r.json().catch(() => ({}));
  if (!r.ok) {
    const e = json.error || {};
    throw new Error(`Graph HTTP ${r.status} code=${e.code} subcode=${e.error_subcode} fbtrace_id=${e.fbtrace_id}: ${e.message || ""}`);
  }
  return json;
}
const sleep = (ms) => new Promise((res) => setTimeout(res, ms));

async function waitFinished(env, id) {
  for (let i = 0; i < 15; i++) {
    const r = await graph(env, "GET", id, { fields: "status_code,status" });
    if (r.status_code === "FINISHED") return;
    if (["ERROR", "EXPIRED"].includes(r.status_code)) throw new Error(`contêiner ${id}: ${r.status_code}`);
    await sleep(5000);
  }
  throw new Error(`contêiner ${id} não ficou FINISHED`);
}
async function container(env, params) {
  const r = await graph(env, "POST", `${env.IG_USER_ID}/media`, params);
  if (!r.id) throw new Error("sem creation id");
  await waitFinished(env, r.id);
  return r.id;
}
function https(url) {
  const u = new URL(url);
  if (u.protocol !== "https:") throw new Error(`URL precisa ser HTTPS pública: ${url}`);
  return url;
}
async function build(env, item) {
  const media = JSON.parse(item.media_json || "[]");
  if (item.type === "image") return container(env, { image_url: https(item.url), caption: item.caption || "" });
  if (item.type === "story") {
    const key = /\.mp4$|\.mov$/i.test(item.url) ? "video_url" : "image_url";
    return container(env, { media_type: "STORIES", [key]: https(item.url) });
  }
  if (item.type === "reel") {
    const p = { media_type: "REELS", video_url: https(item.url), caption: item.caption || "", share_to_feed: "true" };
    if (item.cover_url) p.cover_url = https(item.cover_url);
    return container(env, p);
  }
  if (item.type === "carousel") {
    if (media.length < 2 || media.length > 10) throw new Error("carrossel: 2–10 mídias");
    const children = [];
    for (const m of media) {
      const p = { is_carousel_item: "true", [m.kind === "video" ? "video_url" : "image_url"]: https(m.url) };
      if (m.kind === "video") p.media_type = "VIDEO";
      children.push(await container(env, p));
    }
    return container(env, { media_type: "CAROUSEL", children: children.join(","), caption: item.caption || "" });
  }
  throw new Error(`type inválido: ${item.type}`);
}

export async function runOnce(env) {
  const budget = Math.min(48, Math.max(1, Number(env.DAILY_BUDGET || 12)));
  const live = env.DRY_RUN === "0" && env.ALLOW_PUBLISH === "1";
  const item = await env.DB.prepare(
    "SELECT * FROM queue WHERE status='pending' AND run_after<=unixepoch() ORDER BY run_after,id LIMIT 1").first();
  if (!item) return { status: "empty" };
  const recent = await env.DB.prepare(
    "SELECT COUNT(*) n, MAX(published_at) last FROM queue WHERE status='published' AND published_at>unixepoch()-86400").first();
  if (recent.n >= budget) return { status: "waiting-budget-24h", used: recent.n, budget };
  if (!live) return { status: "dry-run-ok", id: item.id, used: recent.n, budget };
  if (!env.IG_USER_ID || !env.IG_ACCESS_TOKEN) throw new Error("IG_USER_ID/secret IG_ACCESS_TOKEN ausentes");
  const quota = await graph(env, "GET", `${env.IG_USER_ID}/content_publishing_limit`, { fields: "config,quota_usage" });
  const usage = Number(quota.data?.[0]?.quota_usage ?? 0);
  if (usage >= budget) return { status: "waiting-official-quota", usage, budget };
  // Reserva atômica anti-duplicidade antes de publicar.
  const claim = await env.DB.prepare(
    "UPDATE queue SET status='publishing' WHERE id=? AND status='pending'").bind(item.id).run();
  if (!claim.meta.changes) return { status: "skipped-duplicate", id: item.id };
  try {
    const creationId = await build(env, item);
    // Sem retry automático: resultado incerto exige conferir o feed antes.
    const pub = await graph(env, "POST", `${env.IG_USER_ID}/media_publish`, { creation_id: creationId });
    if (!pub.id) throw new Error("publish sem media id (incerto, não repetir)");
    await env.DB.prepare("UPDATE queue SET status='published',media_id=?,published_at=unixepoch() WHERE id=?")
      .bind(pub.id, item.id).run();
    return { status: "published", id: item.id, media_id: pub.id };
  } catch (e) {
    await env.DB.prepare("UPDATE queue SET status='error',error=? WHERE id=?").bind(String(e.message), item.id).run();
    return { status: "error", id: item.id, error: String(e.message) };
  }
}

export default {
  async scheduled(_event, env, ctx) { ctx.waitUntil(runOnce(env)); },
  async fetch(_req, env) { return Response.json(await runOnce(env)); }, // proteja/retire em produção
};
