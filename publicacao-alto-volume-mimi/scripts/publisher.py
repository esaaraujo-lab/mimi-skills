#!/usr/bin/env python3
"""Fila segura de publicação Instagram — MAISON de MiMi.

Padrão: DRY-RUN (não chama a rede). Publicar exige, ao mesmo tempo:
  MIMI_DRY_RUN=0  MIMI_ALLOW_PUBLISH=1  IG_USER_ID  IG_ACCESS_TOKEN (ambiente/cofre)
Nunca coloque token neste arquivo, na fila ou no chat.

Funções (revisão 27/12/2026):
- quota: content_publishing_limit antes de criar; teto efetivo =
  min(orçamento da casa, quota_total - reserva). Nunca criar sem folga.
- polling espaçado: espera inicial 10s imagem / 20s vídeo, depois backoff
  5s dobrando até 30s, máx. 15 consultas (polling apertado queima rate limit).
- creation_id persistido no ledger ANTES do polling: retry de publish reusa
  o mesmo contêiner (filhos de carrossel idem), nunca recria em rajada.
- espaçamento 35 min entre publicações do feed (janela ativa ~07:00–23:30
  comporta ~29 disparos/dia sem rajada).
- stories em orçamento separado do feed (não consomem o orçamento de feed;
  MIMI_STORY_COUNTS_QUOTA=1 se a medição mostrar que consomem quota oficial).
- rate limit (HTTP 429 / code 4 / 32): para, registra code/subcode/fbtrace,
  zero retry no slot — fallback mobile/Business Suite.
- publish incerto (rede caiu / sem media id): marca 'uncertain' e bloqueia
  retry até conferir feed/POSTADOS manualmente.
- MIMI_MEASURE_QUOTA=1: mede quota_usage antes de criar / depois de criar /
  depois de publicar (teste controlado do contêiner fantasma).

Uso:
  python3 publisher.py --queue queue.example.json --dry-run
  python3 publisher.py --queue fila.json --once        # respeita gates do ambiente
  python3 publisher.py --queue fila.json --loop        # fila inteira, espaçada
"""
from __future__ import annotations
import argparse, json, os, sqlite3, sys, time, urllib.parse, urllib.request, urllib.error
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

GRAPH = "https://graph.facebook.com/v21.0"
RATE_LIMIT_CODES = {4, 32}

class ApiError(RuntimeError):
    def __init__(self, status: int, payload: dict):
        e = payload.get("error", {}) if isinstance(payload, dict) else {}
        self.status, self.code, self.subcode = status, e.get("code"), e.get("error_subcode")
        self.fbtrace_id = e.get("fbtrace_id")
        super().__init__(f"Graph HTTP {status} code={self.code} subcode={self.subcode} "
                         f"fbtrace_id={self.fbtrace_id}: {e.get('message','sem mensagem')}")
    @property
    def rate_limited(self) -> bool:
        return self.status == 429 or self.code in RATE_LIMIT_CODES
    def as_dict(self) -> dict:
        return {"http": self.status, "code": self.code,
                "error_subcode": self.subcode, "fbtrace_id": self.fbtrace_id}

@dataclass
class Config:
    ig_user_id: str = ""
    token: str = ""
    dry_run: bool = True
    allow_publish: bool = False
    # Cota auditada da casa: conector ~15/24h móvel -> orçamento 12.
    # Só suba (máx. 48) com app Graph próprio e quota_usage conferido ao vivo.
    daily_budget: int = 12            # feed (image/reel/carousel) / 24h móvel
    story_daily_budget: int = 12      # stories: orçamento separado
    quota_reserve: int = 2            # folga sob quota_total oficial
    story_counts_quota: bool = False  # virar True se medição provar consumo
    measure_quota: bool = False       # teste controlado contêiner fantasma
    min_interval_s: int = 2100        # 35 min entre publicações
    poll_attempts: int = 15
    poll_initial_image_s: float = 10.0
    poll_initial_video_s: float = 20.0
    poll_delay_s: float = 5.0         # backoff: dobra até poll_delay_max_s
    poll_delay_max_s: float = 30.0
    ledger: str = "publisher-ledger.sqlite3"
    @classmethod
    def from_env(cls) -> "Config":
        env = os.environ.get
        return cls(
            ig_user_id=env("IG_USER_ID", ""),
            token=env("IG_ACCESS_TOKEN", ""),
            dry_run=env("MIMI_DRY_RUN", "1") != "0",
            allow_publish=env("MIMI_ALLOW_PUBLISH", "0") == "1",
            daily_budget=max(1, min(48, int(env("MIMI_DAILY_BUDGET", "12")))),
            story_daily_budget=max(1, min(48, int(env("MIMI_STORY_DAILY_BUDGET", "12")))),
            quota_reserve=max(0, int(env("MIMI_QUOTA_RESERVE", "2"))),
            story_counts_quota=env("MIMI_STORY_COUNTS_QUOTA", "0") == "1",
            measure_quota=env("MIMI_MEASURE_QUOTA", "0") == "1",
            min_interval_s=max(60, int(env("MIMI_MIN_INTERVAL_S", "2100"))),
            ledger=env("MIMI_LEDGER", "publisher-ledger.sqlite3"),
        )
    @property
    def live(self) -> bool:
        return not self.dry_run and self.allow_publish

Transport = Callable[[str, str, dict], dict]  # (method, path, params) -> json

def http_transport(cfg: Config) -> Transport:
    def call(method: str, path: str, params: dict) -> dict:
        data = dict(params); data["access_token"] = cfg.token
        url = f"{GRAPH}/{path.lstrip('/')}"
        body = None
        if method == "GET":
            url += "?" + urllib.parse.urlencode(data)
        else:
            body = urllib.parse.urlencode(data).encode()
        req = urllib.request.Request(url, data=body, method=method)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            try: payload = json.loads(e.read().decode() or "{}")
            except Exception: payload = {}
            raise ApiError(e.code, payload) from None
    return call

def require_https(url: str, field: str) -> str:
    p = urllib.parse.urlparse(url or "")
    if p.scheme != "https" or not p.netloc:
        raise ValueError(f"{field} precisa ser URL HTTPS pública direta: {url!r}")
    return url

def validate_item(item: dict) -> None:
    kind = item.get("type")
    if kind not in {"image", "reel", "carousel", "story"}:
        raise ValueError(f"type inválido: {kind!r}")
    if not item.get("id"): raise ValueError("item sem id (chave anti-duplicidade)")
    if kind == "carousel":
        media = item.get("media") or []
        if not 2 <= len(media) <= 10: raise ValueError("carrossel: 2–10 mídias")
        for m in media:
            require_https(m.get("url", ""), "media.url")
            if m.get("kind") not in {"image", "video"}: raise ValueError("media.kind: image|video")
    else:
        require_https(item.get("url", ""), "url")
    if len(item.get("caption", "")) > 2200: raise ValueError("caption > 2200 caracteres")

class Ledger:
    """Registro local: anti-duplicidade + espaçamento + contagem 24h móvel
    (feed e story separados) + creation_ids persistidos p/ reuso em retry."""
    def __init__(self, path: str):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS published("
                        "item_id TEXT PRIMARY KEY, media_id TEXT, route TEXT, ts REAL)")
        cols = [r[1] for r in self.db.execute("PRAGMA table_info(published)")]
        if "item_type" not in cols:
            self.db.execute("ALTER TABLE published ADD COLUMN item_type TEXT DEFAULT 'image'")
        self.db.execute("CREATE TABLE IF NOT EXISTS containers("
                        "item_id TEXT, role TEXT, creation_id TEXT, status TEXT, ts REAL,"
                        "PRIMARY KEY(item_id, role))")
        self.db.commit()
    def done(self, item_id: str) -> bool:
        return self.db.execute("SELECT 1 FROM published WHERE item_id=?", (item_id,)).fetchone() is not None
    def record(self, item_id: str, media_id: str, route: str, ts: float | None = None,
               item_type: str = "image") -> None:
        self.db.execute("INSERT OR IGNORE INTO published VALUES(?,?,?,?,?)",
                        (item_id, media_id, route, ts or time.time(), item_type)); self.db.commit()
    def _route_filter(self, story: bool) -> str:
        return "item_type='story'" if story else "COALESCE(item_type,'image')<>'story'"
    def last_ts(self, story: bool = False) -> float:
        r = self.db.execute(f"SELECT MAX(ts) FROM published WHERE {self._route_filter(story)}").fetchone()
        return r[0] or 0.0
    def count_24h(self, now: float | None = None, story: bool = False) -> int:
        now = now or time.time()
        return self.db.execute(
            f"SELECT COUNT(*) FROM published WHERE ts>? AND {self._route_filter(story)}",
            (now - 86400,)).fetchone()[0]
    # --- creation_id persistido ---
    def get_container(self, item_id: str, role: str) -> tuple[str, str] | None:
        r = self.db.execute("SELECT creation_id,status FROM containers WHERE item_id=? AND role=?",
                            (item_id, role)).fetchone()
        return (r[0], r[1]) if r else None
    def save_container(self, item_id: str, role: str, creation_id: str, status: str = "created") -> None:
        self.db.execute("INSERT OR REPLACE INTO containers VALUES(?,?,?,?,?)",
                        (item_id, role, creation_id, status, time.time())); self.db.commit()
    def set_container_status(self, item_id: str, role: str, status: str) -> None:
        self.db.execute("UPDATE containers SET status=?,ts=? WHERE item_id=? AND role=?",
                        (status, time.time(), item_id, role)); self.db.commit()
    def uncertain(self, item_id: str) -> bool:
        r = self.get_container(item_id, "publish")
        return bool(r and r[1] == "uncertain")

class Publisher:
    def __init__(self, cfg: Config, transport: Transport | None = None,
                 sleep: Callable[[float], None] = time.sleep):
        self.cfg, self.sleep = cfg, sleep
        self.call = transport or http_transport(cfg)
        self.ledger = Ledger(cfg.ledger)

    def quota(self) -> dict | None:
        """Cota oficial ao vivo {usage,total,remaining}; None em dry-run."""
        if not self.cfg.live: return None
        r = self.call("GET", f"{self.cfg.ig_user_id}/content_publishing_limit",
                      {"fields": "config,quota_usage"})
        data = (r.get("data") or [{}])[0]
        usage = int(data.get("quota_usage", 0))
        total = (data.get("config") or {}).get("quota_total")
        total = int(total) if isinstance(total, int) else None
        return {"usage": usage, "total": total,
                "remaining": (total - usage) if total is not None else None}

    def effective_limit(self, q: dict | None) -> int:
        """min(orçamento da casa, quota_total - reserva)."""
        if q and q.get("total") is not None:
            return min(self.cfg.daily_budget, max(0, q["total"] - self.cfg.quota_reserve))
        return self.cfg.daily_budget

    def wait_finished(self, creation_id: str, kind: str = "image") -> None:
        # Espera inicial antes da 1ª consulta: imagem 10s, vídeo/reel 20s.
        self.sleep(self.cfg.poll_initial_video_s if kind in {"video", "reel"}
                   else self.cfg.poll_initial_image_s)
        delay = self.cfg.poll_delay_s
        for _ in range(self.cfg.poll_attempts):
            r = self.call("GET", creation_id, {"fields": "status_code,status"})
            code = r.get("status_code")
            if code == "FINISHED": return
            if code in {"ERROR", "EXPIRED"}:
                raise RuntimeError(f"contêiner {creation_id}: {code} {r.get('status','')}")
            self.sleep(delay)
            delay = min(delay * 2, self.cfg.poll_delay_max_s)
        raise TimeoutError(f"contêiner {creation_id} não ficou FINISHED; "
                           "creation_id salvo, retry reusa sem recriar")

    def container(self, item_id: str, role: str, params: dict, kind: str = "image") -> str:
        saved = self.ledger.get_container(item_id, role)
        if saved and saved[1] not in {"ERROR", "EXPIRED"}:
            cid = saved[0]                      # reuso: nunca recria em retry
        else:
            r = self.call("POST", f"{self.cfg.ig_user_id}/media", params)
            cid = r.get("id")
            if not cid: raise RuntimeError(f"sem creation id: {r}")
            self.ledger.save_container(item_id, role, cid)   # salva ANTES do polling
        try:
            self.wait_finished(cid, kind)
        except RuntimeError:
            self.ledger.set_container_status(item_id, role, "ERROR"); raise
        self.ledger.set_container_status(item_id, role, "FINISHED")
        return cid

    def build_container(self, item: dict) -> str:
        kind, cap, iid = item["type"], item.get("caption", ""), item["id"]
        if kind == "image":
            return self.container(iid, "main", {"image_url": item["url"], "caption": cap})
        if kind == "story":
            is_video = item["url"].lower().split("?")[0].endswith((".mp4", ".mov"))
            key = "video_url" if is_video else "image_url"
            return self.container(iid, "main", {"media_type": "STORIES", key: item["url"]},
                                  "video" if is_video else "image")
        if kind == "reel":
            p = {"media_type": "REELS", "video_url": item["url"], "caption": cap,
                 "share_to_feed": str(item.get("share_to_feed", True)).lower()}
            if item.get("cover_url"): p["cover_url"] = require_https(item["cover_url"], "cover_url")
            return self.container(iid, "main", p, "reel")
        children = []
        for i, m in enumerate(item["media"]):
            p = {"is_carousel_item": "true",
                 ("video_url" if m["kind"] == "video" else "image_url"): m["url"]}
            if m["kind"] == "video": p["media_type"] = "VIDEO"
            children.append(self.container(iid, f"child-{i}", p, m["kind"]))
        return self.container(iid, "main",
                              {"media_type": "CAROUSEL", "children": ",".join(children),
                               "caption": cap})

    def publish_one(self, item: dict, now: float | None = None) -> dict:
        validate_item(item); now = now or time.time()
        iid, story = item["id"], item["type"] == "story"
        if self.ledger.done(iid):
            return {"id": iid, "status": "skipped-duplicate"}
        if self.ledger.uncertain(iid):
            return {"id": iid, "status": "blocked-uncertain",
                    "acao": "conferir feed/POSTADOS antes de qualquer retry"}
        budget = self.cfg.story_daily_budget if story else self.cfg.daily_budget
        used = self.ledger.count_24h(now, story=story)
        last = self.ledger.last_ts(story=story)
        wait = self.cfg.min_interval_s - (now - last)
        if last and wait > 0:
            return {"id": iid, "status": "waiting-spacing", "wait_s": int(wait)}
        if used >= budget:
            return {"id": iid, "status": "waiting-budget-24h",
                    "rota": "story" if story else "feed", "used": used, "budget": budget}
        if not self.cfg.live:
            return {"id": iid, "status": "dry-run-ok", "type": item["type"],
                    "budget_24h": f"{used}/{budget}", "rota": "story" if story else "feed"}
        if not self.cfg.ig_user_id or not self.cfg.token:
            raise RuntimeError("IG_USER_ID/IG_ACCESS_TOKEN ausentes no ambiente/cofre")
        measure: dict[str, Any] = {}
        try:
            # Quota ANTES de criar contêiner (story só se medição provar consumo).
            if not story or self.cfg.story_counts_quota or self.cfg.measure_quota:
                q = self.quota()
                if self.cfg.measure_quota: measure["antes_criar"] = q["usage"] if q else None
                if q and (not story or self.cfg.story_counts_quota) \
                        and q["usage"] >= self.effective_limit(q):
                    return {"id": iid, "status": "waiting-official-quota",
                            "quota_usage": q["usage"], "quota_total": q["total"],
                            "limite_efetivo": self.effective_limit(q)}
            creation_id = self.build_container(item)
            if self.cfg.measure_quota:
                q2 = self.quota(); measure["depois_criar"] = q2["usage"] if q2 else None
        except ApiError as e:
            if e.rate_limited:
                return {"id": iid, "status": "waiting-rate-limit", **e.as_dict(),
                        "acao": "zero retry no slot; fallback mobile/Business Suite"}
            raise
        self.ledger.save_container(iid, "publish", creation_id, "publishing")
        try:
            r = self.call("POST", f"{self.cfg.ig_user_id}/media_publish",
                          {"creation_id": creation_id})
        except ApiError as e:
            # Erro definido da API: não publicou; retry reusa o creation_id salvo.
            self.ledger.set_container_status(iid, "publish", "error")
            if e.rate_limited:
                return {"id": iid, "status": "waiting-rate-limit", **e.as_dict(),
                        "creation_id": creation_id,
                        "acao": "zero retry no slot; fallback mobile/Business Suite"}
            return {"id": iid, "status": "error-publish-retryable", **e.as_dict(),
                    "creation_id": creation_id, "acao": "retry reusa creation_id, sem recriar"}
        except Exception as e:
            # Rede caiu sem resposta: pode ter publicado. Bloqueia retry.
            self.ledger.set_container_status(iid, "publish", "uncertain")
            return {"id": iid, "status": "uncertain", "creation_id": creation_id,
                    "error": str(e), "acao": "conferir feed/POSTADOS antes de repetir"}
        media_id = r.get("id")
        if not media_id:
            self.ledger.set_container_status(iid, "publish", "uncertain")
            return {"id": iid, "status": "uncertain", "creation_id": creation_id,
                    "acao": "publish sem media id; conferir feed/POSTADOS"}
        self.ledger.record(iid, media_id, "graph", now, item_type=item["type"])
        self.ledger.set_container_status(iid, "publish", "published")
        out = {"id": iid, "status": "published", "media_id": media_id,
               "creation_id": creation_id}
        if self.cfg.measure_quota:
            q3 = self.quota(); measure["depois_publicar"] = q3["usage"] if q3 else None
            out["quota_measure"] = measure
        return out

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--queue", required=True)
    ap.add_argument("--dry-run", action="store_true", help="força dry-run (padrão)")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--loop", action="store_true")
    a = ap.parse_args(argv)
    cfg = Config.from_env()
    if a.dry_run or not a.loop and not a.once: cfg.dry_run = True
    queue = json.loads(Path(a.queue).read_text())
    if not isinstance(queue, list): raise SystemExit("fila precisa ser lista JSON")
    pub = Publisher(cfg)
    pending = list(queue)
    while pending:
        item = pending.pop(0)
        try: result = pub.publish_one(item)
        except Exception as e:  # item ruim não trava a fila
            result = {"id": item.get("id"), "status": "error", "error": str(e)}
        print(json.dumps(result, ensure_ascii=False), flush=True)
        if a.once: break
        if not a.loop: continue
        if result["status"] == "waiting-spacing":
            pending.insert(0, item)          # volta p/ frente após o espaçamento
            time.sleep(result["wait_s"])
        elif result["status"] in {"waiting-budget-24h", "waiting-official-quota",
                                  "waiting-rate-limit"}:
            break                            # janela/cota: para, não martela a API
        elif result["status"] == "published" and pending:
            time.sleep(cfg.min_interval_s)   # 35 min entre publicações
    return 0

if __name__ == "__main__":
    sys.exit(main())
