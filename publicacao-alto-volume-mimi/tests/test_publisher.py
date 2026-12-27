import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from publisher import Config, Publisher, validate_item

class Fake:
    def __init__(self): self.calls = []; self.polls = 0
    def __call__(self, method, path, params):
        self.calls.append((method, path, dict(params)))
        if "content_publishing_limit" in path:
            return {"data": [{"quota_usage": 3, "config": {"quota_total": 50}}]}
        if method == "POST" and path.endswith("/media"): return {"id": f"c{len(self.calls)}"}
        if method == "GET":
            self.polls += 1
            return {"status_code": "IN_PROGRESS" if self.polls % 2 else "FINISHED"}
        if path.endswith("/media_publish"): return {"id": "media-1"}
        raise AssertionError(path)

def cfg(tmp, **kw):
    base = dict(ig_user_id="IG_USER_ID", token="TOKEN-DE-TESTE", dry_run=False,
                allow_publish=True, ledger=str(Path(tmp) / "l.sqlite3"), poll_delay_s=0)
    base.update(kw); return Config(**base)

ITEM = {"id": "x1", "type": "carousel", "caption": "oi", "media": [
    {"kind": "image", "url": "https://cdn.exemplo/a.jpg"},
    {"kind": "image", "url": "https://cdn.exemplo/b.jpg"}]}

class T(unittest.TestCase):
    def test_dry_run_sem_rede(self):
        with tempfile.TemporaryDirectory() as t:
            f = Fake(); p = Publisher(cfg(t, dry_run=True), transport=f, sleep=lambda s: None)
            self.assertEqual(p.publish_one(ITEM)["status"], "dry-run-ok"); self.assertEqual(f.calls, [])
    def test_carrossel_polling_e_antiduplicidade(self):
        with tempfile.TemporaryDirectory() as t:
            f = Fake(); p = Publisher(cfg(t), transport=f, sleep=lambda s: None)
            self.assertEqual(p.publish_one(ITEM)["status"], "published")
            self.assertEqual(p.publish_one(ITEM)["status"], "skipped-duplicate")
            kinds = [c[1].split("/")[-1] for c in f.calls]
            self.assertEqual(kinds.count("media"), 3)          # 2 filhos + pai
            self.assertEqual(kinds.count("media_publish"), 1)
    def test_orcamento_e_espacamento(self):
        with tempfile.TemporaryDirectory() as t:
            p = Publisher(cfg(t, daily_budget=1), transport=Fake(), sleep=lambda s: None)
            p.ledger.record("antes", "m", "graph", ts=1000.0)
            self.assertEqual(p.publish_one(ITEM, now=1000.0 + 7200)["status"], "waiting-budget-24h")
            p2 = Publisher(cfg(t, daily_budget=9, min_interval_s=1800), transport=Fake(), sleep=lambda s: None)
            self.assertEqual(p2.publish_one(ITEM, now=1000.0 + 60)["status"], "waiting-spacing")
    def test_url_invalida(self):
        with self.assertRaises(ValueError):
            validate_item({"id": "y", "type": "image", "url": "http://x/a.jpg"})

if __name__ == "__main__": unittest.main()
