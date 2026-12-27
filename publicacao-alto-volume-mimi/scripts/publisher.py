#!/usr/bin/env python3
"""Fila segura de publicação Instagram — MAISON de MiMi.

Padrão: DRY-RUN (não chama a rede). Publicar exige, ao mesmo tempo:
  MIMI_DRY_RUN=0  MIMI_ALLOW_PUBLISH=1  IG_USER_ID  IG_ACCESS_TOKEN (ambiente/cofre)
Nunca coloque token neste arquivo, na fila ou no chat.

Uso:
  python3 publisher.py --queue queue.example.json --dry-run
  python3 publisher.py --queue fila.json --once        # respeita gates do ambiente
  python3 publisher.py --queue fila.json --loop        # 1 item por intervalo
"""
from __future__ import annotations
import argparse, json, os, sqlite3, sys, time, urllib.parse, urllib.request, urllib.error
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

GRAPH = "https://graph.facebook.com/v21.0"

class ApiError(RuntimeError):
    def __init__(self, status: int, payload: dict):
        e = payload.get("error", {}) if isinstance(payload, dict) else {}
        self.status, self.code, self.subcode = status, e.get("code"), e.get("error_subcode")
        self.fbtrace_id = e.get("fbtrace_id")
        super().__init__(f"Graph HTTP {status} code={self.code} subcode={self.subcode} "
                         f"fbtrace_id={self.fbtrace_id}: {e.get('message','sem mensagem')}")

@dataclass
class Config:
    ig_user_id: str = ""
    token: str = ""
    dry_run: bool = True
    allow_publish: bool = False
    # Cota auditada da casa: conector ~15/24h móvel -> orçamento 12.
    # Só suba (máx. 48) com app Graph próprio e quota_usage conferido ao vivo.
    daily_budget: int = 12
    min_interval_s: int = 1800          # 30 min entre publicações
    poll_attempts: int = 15
    poll_delay_s: float = 5.0
    ledger: str = "publisher-ledger.sqlite3"
    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            ig_user_id=os.environ.get("IG_USER_ID", ""),
            token=os.environ.get("IG_ACCESS_TOKEN", ""),
            dry_run=os.environ.get("MIMI_DRY_RUN", "1") != "0",
            allow_publish=os.environ.get("MIMI_ALLOW_PUBLISH", "0") == "1",
            daily_budget=max(1, min(48, int(os.environ.get("MIMI_DAILY_BUDGET", "12")))),
            min_interval_s=max(60, int(os.environ.get("MIMI_MIN_INTERVAL_S", "1800"))),
            ledger=os.environ.get("MIMI_LEDGER", "publisher-ledger.sqlite3"),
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
    """Registro local: anti-duplicidade + espaçamento + contagem 24h móvel."""
    def __init__(self, path: str):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS published("
                        "item_id TEXT PRIMARY KEY, media_id TEXT, route TEXT, ts REAL)")
        self.db.commit()
    def done(self, item_id: str) -> bool:
        return self.db.execute("SELECT 1 FROM published WHERE item_id=?", (item_id,)).fetchone() is not None
    def record(self, item_id: str, media_id: str, route: str, ts: float | None = None) -> None:
        self.db.execute("INSERT OR IGNORE INTO published VALUES(?,?,?,?)",
                        (item_id, media_id, route, ts or time.time())); self.db.commit()
    def last_ts(self) -> float:
        r = self.db.execute("SELECT MAX(ts) FROM published").fetchone(); return r[0] or 0.0
    def count_24h(self, now: float | None = None) -> int:
        now = now or time.time()
        return self.db.execute("SELECT COUNT(*) FROM published WHERE ts>?", (now - 86400,)).fetchone()[0]

class Publisher:
    def __init__(self, cfg: Config, transport: Transport | None = None,
                 sleep: Callable[[float], None] = time.sleep):
        self.cfg, self.sleep = cfg, sleep
        self.call = transport or http_transport(cfg)
        self.ledger = Ledger(cfg.ledger)

    def quota_usage(self) -> int | None:
        """Cota oficial ao vivo; None em dry-run (sem rede)."""
        if not self.cfg.live: return None
        r = self.call("GET", f"{self.cfg.ig_user_id}/content_publishing_limit",
                      {"fields": "config,quota_usage"})
        data = (r.get("data") or [{}])[0]
        return int(data.get("quota_usage", 0))

    def wait_finished(self, creation_id: str) -> None:
        for _ in range(self.cfg.poll_attempts):
            r = self.call("GET", creation_id, {"fields": "status_code,status"})
            code = r.get("status_code")
            if code == "FINISHED": return
            if code in {"ERROR", "EXPIRED"}:
                raise RuntimeError(f"contêiner {creation_id}: {code} {r.get('status','')}")
            self.sleep(self.cfg.poll_delay_s)
        raise TimeoutError(f"contêiner {creation_id} não ficou FINISHED; item abortado, fila segue")

    def container(self, params: dict) -> str:
        r = self.call("POST", f"{self.cfg.ig_user_id}/media", params)
        cid = r.get("id")
        if not cid: raise RuntimeError(f"sem creation id: {r}")
        self.wait_finished(cid)
        return cid

    def build_container(self, item: dict) -> str:
        kind, cap = item["type"], item.get("caption", "")
        if kind == "image":
            return self.container({"image_url": item["url"], "caption": cap})
        if kind == "story":
            key = "video_url" if item["url"].lower().endswith((".mp4", ".mov")) else "image_url"
            return self.container({"media_type": "STORIES", key: item["url"]})
        if kind == "reel":
            p = {"media_type": "REELS", "video_url": item["url"], "caption": cap,
                 "share_to_feed": str(item.get("share_to_feed", True)).lower()}
            if item.get("cover_url"): p["cover_url"] = require_https(item["cover_url"], "cover_url")
            return self.container(p)
        children = []
        for m in item["media"]:
            p = {"is_carousel_item": "true",
                 ("video_url" if m["kind"] == "video" else "image_url"): m["url"]}
            if m["kind"] == "video": p["media_type"] = "VIDEO"
            children.append(self.container(p))
        return self.container({"media_type": "CAROUSEL", "children": ",".join(children), "caption": cap})

    def publish_one(self, item: dict, now: float | None = None) -> dict:
        validate_item(item); now = now or time.time()
        if self.ledger.done(item["id"]):
            return {"id": item["id"], "status": "skipped-duplicate"}
        wait = self.cfg.min_interval_s - (now - self.ledger.last_ts())
        if self.ledger.last_ts() and wait > 0:
            return {"id": item["id"], "status": "waiting-spacing", "wait_s": int(wait)}
        if self.ledger.count_24h(now) >= self.cfg.daily_budget:
            return {"id": item["id"], "status": "waiting-budget-24h"}
        if not self.cfg.live:
            return {"id": item["id"], "status": "dry-run-ok", "type": item["type"],
                    "budget_24h": f"{self.ledger.count_24h(now)}/{self.cfg.daily_budget}"}
        if not self.cfg.ig_user_id or not self.cfg.token:
            raise RuntimeError("IG_USER_ID/IG_ACCESS_TOKEN ausentes no ambiente/cofre")
        usage = self.quota_usage()
        if usage is not None and usage >= self.cfg.daily_budget:
            return {"id": item["id"], "status": "waiting-official-quota", "quota_usage": usage}
        creation_id = self.build_container(item)
        # Sem retry automático aqui: falha incerta pode já ter publicado.
        # Conferir feed/POSTADOS antes de qualquer nova tentativa manual.
        r = self.call("POST", f"{self.cfg.ig_user_id}/media_publish", {"creation_id": creation_id})
        media_id = r.get("id")
        if not media_id: raise RuntimeError(f"publish sem media id (incerto, não repetir): {r}")
        self.ledger.record(item["id"], media_id, "graph", now)
        return {"id": item["id"], "status": "published", "media_id": media_id}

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
    for item in queue:
        try: print(json.dumps(pub.publish_one(item), ensure_ascii=False))
        except Exception as e:  # item ruim não trava a fila
            print(json.dumps({"id": item.get("id"), "status": "error", "error": str(e)}, ensure_ascii=False))
        if a.once: break
        if a.loop: time.sleep(cfg.min_interval_s)
    return 0

if __name__ == "__main__":
    sys.exit(main())
