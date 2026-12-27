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

from publisher import ApiError

class FakeQuota(Fake):
    def __init__(self, usage, total=50):
        super().__init__(); self.usage, self.total = usage, total
    def __call__(self, method, path, params):
        if "content_publishing_limit" in path:
            self.calls.append((method, path, dict(params)))
            return {"data": [{"quota_usage": self.usage, "config": {"quota_total": self.total}}]}
        return super().__call__(method, path, params)

class FakePublishFailOnce(Fake):
    def __init__(self): super().__init__(); self.failed = False
    def __call__(self, method, path, params):
        if path.endswith("/media_publish") and not self.failed:
            self.failed = True; self.calls.append((method, path, dict(params)))
            raise ApiError(400, {"error": {"code": 9007, "error_subcode": 2207027,
                                           "fbtrace_id": "FT1", "message": "media not ready"}})
        return super().__call__(method, path, params)

class FakeRateLimit(Fake):
    def __call__(self, method, path, params):
        if method == "POST" and path.endswith("/media"):
            self.calls.append((method, path, dict(params)))
            raise ApiError(429, {"error": {"code": 4, "fbtrace_id": "FT2", "message": "rate"}})
        return super().__call__(method, path, params)

class FakeUncertain(Fake):
    def __call__(self, method, path, params):
        if path.endswith("/media_publish"):
            self.calls.append((method, path, dict(params)))
            raise ConnectionError("rede caiu")
        return super().__call__(method, path, params)

IMG = {"id": "i1", "type": "image", "caption": "oi", "url": "https://cdn.exemplo/a.jpg"}
STORY = {"id": "s1", "type": "story", "url": "https://cdn.exemplo/s.jpg"}

class T2(unittest.TestCase):
    def test_quota_total_menos_reserva(self):
        with tempfile.TemporaryDirectory() as t:
            # orçamento casa alto, mas quota_total 50 - reserva 2 = 48; usage 48 bloqueia
            p = Publisher(cfg(t, daily_budget=48), transport=FakeQuota(48), sleep=lambda s: None)
            r = p.publish_one(IMG); self.assertEqual(r["status"], "waiting-official-quota")
            self.assertEqual(r["limite_efetivo"], 48)
            p2 = Publisher(cfg(t, daily_budget=12), transport=FakeQuota(12), sleep=lambda s: None)
            self.assertEqual(p2.publish_one(IMG)["status"], "waiting-official-quota")
    def test_story_orcamento_separado(self):
        with tempfile.TemporaryDirectory() as t:
            f = FakeQuota(49)  # feed estourado não bloqueia story
            p = Publisher(cfg(t, daily_budget=1), transport=f, sleep=lambda s: None)
            p.ledger.record("antes", "m", "graph", ts=1000.0, item_type="image")
            r = p.publish_one(STORY, now=1000.0 + 7200)
            self.assertEqual(r["status"], "published")
            self.assertFalse(any("content_publishing_limit" in c[1] for c in f.calls))
    def test_creation_id_reusado_em_retry(self):
        with tempfile.TemporaryDirectory() as t:
            f = FakePublishFailOnce()
            p = Publisher(cfg(t), transport=f, sleep=lambda s: None)
            r1 = p.publish_one(ITEM); self.assertEqual(r1["status"], "error-publish-retryable")
            media_antes = [c for c in f.calls if c[1].endswith("/media")]
            r2 = p.publish_one(ITEM); self.assertEqual(r2["status"], "published")
            media_depois = [c for c in f.calls if c[1].endswith("/media")]
            self.assertEqual(len(media_antes), len(media_depois))  # zero contêiner novo
            self.assertEqual(r1["creation_id"], r2["creation_id"])
    def test_rate_limit_para_sem_retry(self):
        with tempfile.TemporaryDirectory() as t:
            p = Publisher(cfg(t), transport=FakeRateLimit(), sleep=lambda s: None)
            r = p.publish_one(IMG)
            self.assertEqual(r["status"], "waiting-rate-limit"); self.assertEqual(r["code"], 4)
    def test_publish_incerto_bloqueia(self):
        with tempfile.TemporaryDirectory() as t:
            p = Publisher(cfg(t), transport=FakeUncertain(), sleep=lambda s: None)
            self.assertEqual(p.publish_one(IMG)["status"], "uncertain")
            self.assertEqual(p.publish_one(IMG)["status"], "blocked-uncertain")
    def test_polling_espera_inicial_e_backoff(self):
        with tempfile.TemporaryDirectory() as t:
            sleeps = []
            p = Publisher(cfg(t, poll_initial_image_s=10, poll_initial_video_s=20,
                              poll_delay_s=5, poll_delay_max_s=30),
                          transport=Fake(), sleep=sleeps.append)
            p.publish_one(IMG)
            self.assertEqual(sleeps[0], 10)          # espera antes da 1ª consulta
            self.assertTrue(all(s <= 30 for s in sleeps))
    def test_espacamento_padrao_35min(self):
        self.assertEqual(Config().min_interval_s, 2100)
