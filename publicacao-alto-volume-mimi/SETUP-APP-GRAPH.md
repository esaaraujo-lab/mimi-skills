# Setup app Graph — publicador MiMi (27/12/2026)

Estado conferido nesta VM:
- `scripts/publisher.py` + `quota_check.py` prontos, dry-run padrão, trava dupla
  (`MIMI_DRY_RUN=0` + `MIMI_ALLOW_PUBLISH=1`), ledger anti-duplicidade, orçamento 12/24h.
- Sem `IG_USER_ID`/`IG_ACCESS_TOKEN` no ambiente; cofre só tem logins
  facebook.com/instagram.com (usuário/senha), nenhum token Graph.
- App Meta existente: Mimichat. Em 27/12/2026 as permissões de publicação
  foram adicionadas e estão "Pronto para teste": `instagram_business_content_publish`,
  `instagram_business_basic`, `instagram_basic`, `instagram_content_publish`,
  `pages_read_engagement`, `pages_show_list`. Token NÃO gerado. Conta de teste
  listada na tela era @mimimimimosstore, não @maison.demimi — conferir/adicionar
  @maison.demimi como testadora antes de gerar token. Acesso Avançado/Revisão
  só para contas sem função no app.
- Storage público: rota candidata = upload de mídia da loja
  (`custom.mimi-loja` → `mimi_api.py media_upload`, URL pública fabiana.eu.org),
  implementado mas nunca testado ao vivo; confirmar arquivo/produto antes.
  Alternativa: Cloudflare R2 (wrangler não instalado nesta VM).

Para terminar (ordem):
1. ~~Permissões~~ feitas 27/12 (acima). Falta: @maison.demimi como testadora
   do app (portfólio Maison.De.MiMi já vinculado, confirmado 27/12).
2. Gerar token de longa duração da Página/IG pelo fluxo oficial e guardar
   SOMENTE no cofre/secret (`wrangler secret put IG_ACCESS_TOKEN` ou ambiente
   do cron) — nunca chat, código, fila ou backup.
3. Preencher `IG_USER_ID` (id numérico da conta IG profissional) no ambiente.
4. Testar cota (somente leitura): `python3 scripts/quota_check.py`
   → registrar `quota_usage`/`quota_total` reais antes de subir orçamento.
5. Testar storage: subir 1 slide aprovado via `media_upload`, conferir URL
   pública HTTPS direta (sem redirect/login) e montar fila real.
6. Publicar 1 item controlado com as duas travas abertas; medir delta de
   `quota_usage` antes/depois; só então ajustar `MIMI_DAILY_BUDGET` (teto 48).
7. App Review da Meta só com ok do dono; em modo dev/testador publica só
   nas contas do app — suficiente para a @maison.demimi se ela for testadora.
