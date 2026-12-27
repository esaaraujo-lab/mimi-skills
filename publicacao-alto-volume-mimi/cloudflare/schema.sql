CREATE TABLE IF NOT EXISTS queue (
  id TEXT PRIMARY KEY,               -- chave anti-duplicidade, ex.: 2026-12-28-0920-carrossel
  type TEXT NOT NULL CHECK (type IN ('image','reel','carousel','story')),
  url TEXT, cover_url TEXT,
  media_json TEXT NOT NULL DEFAULT '[]',  -- carrossel: [{"kind":"image","url":"https://..."}]
  caption TEXT NOT NULL DEFAULT '',
  run_after INTEGER NOT NULL DEFAULT 0,   -- unixepoch do slot
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','publishing','published','error')),
  media_id TEXT, published_at INTEGER, error TEXT
);
CREATE INDEX IF NOT EXISTS idx_queue_due ON queue(status, run_after);
-- Exemplo (placeholders; legenda final da cliente, sem preço se sem estoque):
-- INSERT INTO queue(id,type,url,caption,run_after) VALUES
-- ('2026-12-28-1120-reel-exemplo','reel','https://SEU-STORAGE-PUBLICO.exemplo/reel.mp4','Legenda final.',0);
