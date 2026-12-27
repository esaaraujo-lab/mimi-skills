---
name: mcps-instagram
description: Mapa dos MCPs de Instagram mais avaliados — o que cada um faz, o que exige e como instalar. Use quando for avaliar ou comparar um MCP de Instagram, ou antes de propor qualquer integração por MCP. Nada aqui está instalado.
---

# MCPs de Instagram — MAISON de MiMi

> **CONGELADO (o dono, 15/12/2026):** nenhum MCP de Instagram instalado nem a instalar sem ordem expressa; a MiMi publica pelo conector oficial. Mapa abaixo é só referência histórica.

> Documento de referência, não de instalação. **Nenhum MCP desta lista está instalado.** Criado 05/12/2026 a pedido do dono. Verificado por busca na web em 05/12/2026 (estrelas e versões conferidas em registros públicos — Glama, Serverdex, bestmcp.it).

## Decisão registrada (o dono, 05/12/2026)

- **A MiMi publica pelo `instagram-cli` oficial** (conector Instagram, conta @maison.demimi, account_id 17841443026980435). Nenhum MCP substitui isso.
- **Nenhum MCP foi instalado e nenhuma credencial foi salva.** Os três MCPs que exigem token Meta não foram configurados — instalar qualquer um deles exige ordem expressa do dono + token pela entrada segura (nunca em chat, nunca em arquivo).
- **Único candidato a uso futuro: `jindratilk/reels-research-mcp`** — é o único keyless (sem credencial), só leitura, e serve à pesquisa de reels (`pesquisa-reels-virais`). Mesmo ele, só depois de ordem do dono e de teste isolado.
- Por que não os outros: todos os demais exigem token de acesso Meta de longa duração e/ou app próprio na Meta — duplicam o que o `instagram-cli` já faz, com mais superfície de credencial e mais risco de conta.

## Os 4 MCPs

### 1. jindratilk/reels-research-mcp — 3 estrelas, MIT — SEM CHAVE (keyless)

**O que faz:** lê reels públicos do Instagram **sem login**: detalhes (autor, legenda, likes, comentários, data, duração), transcrição local com timestamps (Parakeet Redux, modelo local), frames reais do vídeo, prévia de comentários e capa. Até 20 reels por chamada. 3 tools: `reels_fetch`, `reels_links` (coleta links de reels de páginas web), `reels_doctor` (checa o ambiente).

**O que exige:** nada de credencial. Precisa de Node.js, `yt-dlp`, `ffmpeg` e do ambiente Python local de speech-to-text (instalado pelo `--setup`). Sem busca anônima no Instagram — os URLs dos reels vêm do usuário ou de páginas web (`reels_links`).

**Instalação (documentada, NÃO executada):**

```bash
npx -y github:jindratilk/reels-research-mcp --setup
```

**Para a MiMi:** único candidato a uso futuro — encaixa em `instagram-claude/pesquisa-reels-virais` (transcrição + frames sem baixar MP4 de terceiros na mão). Limite: projeto novo (out/2026, sem releases), poucos usuários — testar isolado antes de qualquer uso real.

### 2. mcpware/instagram-mcp — 97 estrelas, MIT — exige INSTAGRAM_ACCESS_TOKEN

**O que faz:** 23 tools sobre a Graph API oficial: perfil, posts, insights da conta e por post, publicar mídia/carrossel/reel, comentários (ler/postar/responder/apagar/ocultar), DMs (ler/enviar — exige Advanced Access da Meta), hashtags, stories, menções, business discovery, limite de publicação.

**O que exige:** conta Instagram Business ou Creator ligada a uma Página do Facebook + app Meta próprio + **token de longa duração** (`INSTAGRAM_ACCESS_TOKEN`, 60 dias) + `INSTAGRAM_ACCOUNT_ID` + `INSTAGRAM_API_VERSION` (padrão v19.0). Permissões: `instagram_basic`, `pages_show_list`, `pages_read_engagement`, `instagram_content_publish`, `instagram_manage_insights`, `instagram_manage_comments`.

**Instalação (documentada, NÃO executada):**

```bash
npx /instagram-mcp
```

```json
{
 "mcpServers": {
 "instagram-mcp": {
 "command": "npx",
 "args": ["-y", "/instagram-mcp"],
 "env": {
 "INSTAGRAM_ACCESS_TOKEN": "seu-token-de-longa-duracao",
 "INSTAGRAM_ACCOUNT_ID": "17841443026980435"
 }
 }
 }
}
```

**Para a MiMi:** NÃO instalado — duplica o `instagram-cli` (que já publica e lê insights) e exigiria guardar token Meta fora do cofre do conector. DMs só com App Review.

### 3. joinhackyard/instagram-account-mcp — 2 estrelas, MIT — exige criar app Meta, tokens no keychain do SO

**O que faz:** opera uma conta profissional inteira a partir do cliente MCP: publicar e agendar reels, carrosséis, fotos e stories, testar trial reels (A/B), responder comentários e DMs, ler insights, pesquisar hashtags e concorrentes. Roda local, fala só com a API oficial da Meta. Cada escrita passa por aprovação.

**O que exige:** Node.js 22.13+, conta Instagram Business ou Creator, **criar o próprio app Meta** (login Facebook: app tipo Business, produtos Instagram + Facebook Login for Business, redirect `http://localhost:8765/callback`; ou login Instagram: use case "Manage messaging & content", conta como Instagram Tester). Tokens ficam no **keychain do SO** (nunca em chat). ffmpeg recomendado (conversão de mídia, transcrição, reels de vídeos longos).

**Instalação (documentada, NÃO executada):**

```bash
npx /instagram-account-mcp setup
```

O setup guiado (6 passos, ~10 min) cria o app, conecta a conta e configura Claude Desktop, Claude Code, Cursor, Windsurf, Codex e Hermes.

**Para a MiMi:** NÃO instalado — é o mais completo para operar conta, mas exige app Meta próprio e duplicaria o `instagram-cli` + os crons diários (que já agendam com trava de aprovação). Projeto muito novo (v0.1.0, nov/2026).

### 4. adelaidasofia/instagram-mcp — 24 estrelas, MIT — Graph API multi-conta, DMs só com App Review

**O que faz:** 29 tools sobre a Graph API oficial: contas (adicionar/listar/remover, conta padrão), perfil, mídia, insights (conta/mídia/audiência), publicar imagem/vídeo/reel/carrossel/story, limite de publicação, comentários, descoberta (hashtag/menção/business) e DMs. **Multi-conta desde o primeiro dia** — um servidor para várias contas, cada uma com seu token.

**O que exige:** conta Instagram Profissional (Business ou Creator) ligada a uma Página do Facebook + **token de longa duração** com `instagram_basic` + `instagram_content_publish` + `instagram_manage_comments` + `instagram_manage_insights` + o `ig_user_id` numérico. Python 3.10+. Tokens vão para o **keychain do SO** (macOS) ou arquivo `chmod 600` (outras plataformas), nunca no arquivo de metadados e nunca devolvidos por nenhuma tool. **DMs exigem `instagram_manage_messages`, que a Meta só concede via App Review** (semanas, mais rígido em 2025–2026).

**Instalação (documentada, NÃO executada):**

```bash
pip install adelaidasofia-instagram-mcp
# ou: uvx adelaidasofia-instagram-mcp
```

```bash
claude mcp add instagram-mcp --env INSTAGRAM_MCP_ACCESS_TOKEN='<token>' --transport stdio -- uvx adelaidasofia-instagram-mcp
```

**Para a MiMi:** NÃO instalado — multi-conta não é necessidade da MiMi (uma conta só, @maison.demimi); o `instagram-cli` já cobre publicar + insights sem token extra guardado fora do conector.

## Comparativo rápido

| MCP | Estrelas | Licença | Ferramentas | Credencial | Publica? | DMs? | Status na MiMi |
|---|---|---|---|---|---|---|---|
| jindratilk/reels-research-mcp | 3 | MIT | 3 | nenhuma (keyless) | não (só leitura) | não | **candidato futuro** |
| mcpware/instagram-mcp | 97 | MIT | 23 | INSTAGRAM_ACCESS_TOKEN + ACCOUNT_ID | sim | sim (App Review) | não instalado |
| joinhackyard/instagram-account-mcp | 2 | MIT | — | app Meta próprio, tokens no keychain | sim (+ agendamento, trial reels) | sim | não instalado |
| adelaidasofia/instagram-mcp | 24 | MIT | 29 | token longa duração + ig_user_id | sim | só com App Review | não instalado |

## Regras se um dia instalarem um deles

1. Ordem expressa do dono, antes de qualquer comando.
2. Token/chave **só pela entrada segura** (cofre) — nunca em chat, nunca em `.env`, nunca em arquivo de config versionado.
3. Nunca publicar por MCP sem a trava de aprovação (`~/workspace/qc/aprovacoes/`) — a mesma que vale para o `instagram-cli`.
4. CTA "comenta X" continua proibido (regra 6); nada de resposta automática de DM/comentário — a MiMi responde manual.
5. Atualizar este arquivo com a data da instalação, o MCP escolhido e o que mudou.

Ver também: conector Instagram (`/opt/hatch/connectors/instagram/CONNECTOR.md`), `instagram-claude/SKILL.md` (hub), `master-instagram/SKILL.md` (sub-master), `instagram-claude/pesquisa-reels-virais/SKILL.md` (uso de pesquisa do keyless).

## Enriquecimento operacional (13/12/2026)

**Procedimento de avaliação (antes de propor qualquer MCP):**
1. Perguntar o que falta que o `instagram-cli` oficial não faz. Se a resposta é "nada", a avaliação termina aqui: MCP não se instala por novidade.
2. Classificar o candidato: keyless/só leitura × exige token Meta/app próprio. Token novo = superfície de credencial nova — precisa de ganho concreto e ordem expressa do dono.
3. Auditar antes de rodar qualquer comando: licença, manutenção, o que a tool lê/escreve, onde o token fica, se há chave embutida ou envio a terceiro.
4. Se um dia instalar: teste isolado primeiro, token só pela entrada segura/cofre, mesma trava de aprovação dos crons e atualização deste arquivo com data e o que mudou.
5. Pesquisa de reels é o único caso de uso candidato hoje (keyless); publicar/DM/comentário automático continua fora.

**Exemplo da casa:** decisão registrada 05/12 — nenhum dos 4 MCPs instalado, nenhuma credencial salva; `jindratilk/reels-research-mcp` é o único candidato futuro por ser keyless e só leitura, encaixando em `pesquisa-reels-virais`. Os outros três duplicam o conector oficial exigindo token de longa duração.

**Erros registrados a evitar:** colar token em config versionada, chat ou `.env`; instalar para "testar rapidinho" sem ordem; publicar por MCP furando o marcador de aprovação; prometer DM automática (App Review + decisão da casa de responder manual); tratar estrela no GitHub como prova de segurança.

**Critério de aceite/QC:** proposta só avança com lacuna nomeada, auditoria registrada, ordem do dono e plano de credencial no cofre. Sem isso, o estado correto é o atual: documentado e não instalado.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
