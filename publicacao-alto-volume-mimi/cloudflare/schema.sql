CREATE TABLE IF NOT EXISTS queue (
  id TEXT PRIMARY KEY,               -- chave anti-duplicidade, ex.: 2026-12-28-0920-carrossel
  type TEXT NOT NULL CHECK (type IN ('image','reel','carousel','story')),
  url TEXT, cover_url TEXT,
  media_json TEXT NOT NULL DEFAULT '[]',  -- carrossel: [{"kind":"image","url":"https://..."}]
  caption TEXT NOT NULL DEFAULT '',
  run_after INTEGER NOT NULL DEFAULT 0,   -- unixepoch do slot
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK (status IN ('pending','publishing','published','error','uncertain')),
  media_id TEXT, published_at INTEGER, error TEXT,
  creation_id TEXT,                  -- contêiner pai/main salvo ANTES do polling (retry reusa)
  children_json TEXT NOT NULL DEFAULT '[]', -- creation_ids dos filhos do carrossel
  attempts INTEGER NOT NULL DEFAULT 0     -- teto 3 em erro definido; incerto não repete
);
CREATE INDEX IF NOT EXISTS idx_queue_due ON queue(status, run_after);
-- Migração de base existente:
-- ALTER TABLE queue ADD COLUMN creation_id TEXT;
-- ALTER TABLE queue ADD COLUMN children_json TEXT NOT NULL DEFAULT '[]';
-- ALTER TABLE queue ADD COLUMN attempts INTEGER NOT NULL DEFAULT 0;
-- Exemplo (placeholders; legenda final da cliente, sem preço se sem estoque):
-- INSERT INTO queue(id,type,url,caption,run_after) VALUES
-- ('2026-12-28-1120-reel-exemplo','reel','https://SEU-STORAGE-PUBLICO.exemplo/reel.mp4','Legenda final.',0);
