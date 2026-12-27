---
name: instagram-claude
description: Skill do Claude para o Instagram, adaptada à MAISON de MiMi — operação via API oficial (instagram-cli), legenda, carrossel, stories, reels, viral, plano, perfil, hashtags, ganchos, audiência e reaproveitamento, tudo sob as regras da MiMi. Use quando for escrever, planejar, publicar ou analisar qualquer coisa no @maison.demimi.
---

# Instagram (skill do Claude, adaptada à MiMi) — MAISON de MiMi

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc`. As regras de lá valem por cima de qualquer skill externa — inclusive desta. Fonte original: `~/workspace/pacote-skills-mimi/externas/instagram-claude-skill` (Graph API v25, script `ig_api.py`) + `instagram-agent-skill` (13 sub-skills + scripts) + `instagram-skills` (9 sub-skills). Adaptado em 05/12/2026.

## 1. O que mudou na adaptação (o que NÃO veio do original)

- **Publicação é pelo `instagram-cli`, não pelo `ig_api.py`.** O script original exige token em `.env` + URL pública da mídia. A MiMi já publica pelo conector oficial (`instagram-cli`, conta @maison.demimi, account_id 17841443026980435, arquivos locais). **`ig_api.py` foi descartado** — não copiar, não rodar, não pedir token. Comandos equivalentes: `post-feed --file ... --publish-at ...`, `post-story`, `post-reel` (ver conector Instagram).
- **Nada publica sozinho.** Toda publicação/agendamento passa pela aprovação do dono (marcador em `~/workspace/qc/aprovacoes/`) — o "confirm before publishing" do original virou a trava dos crons.
- **Stories não agendam** (`--publish-at` dá erro 400 "Meta One Required") — vão pelos crons diários com marcador. Figurinhas (enquete, link, pergunta) **não existem na API** — só no app, pelo dono.
- **CTA "comenta X que eu te mando" PROIBIDO pela regra 6, sem exceção** — em todas as sub-skills o CTA é salvar / marcar uma amiga / WhatsApp (11) 95854-6078. O original pedia "comment a keyword" — descartado.
- **Regra anti-repetição (o dono, 05/12/2026):** gancho, texto, cor e CTA usados não voltam — conferir `POSTADOS.json` antes de criar.
- **Sem preço quando esgotado; sem marca de designer; foto real do produto (Regra nº 0); metadados MiMi (Regra nº 3); fundo azul #1A2E5A + 60-30-10.**
- **Descartado:** `ig-comment`, `ig-reply`, `ig-dm` (resposta automática de DM/comentário — a MiMi responde manual); `ig-human` (humanizador genérico — a voz é a da Fabiana, 1ª pessoa, definida no BRAND-CONTEXT); `ig-audit` (auditoria de conta — coberta por `perfil`); qualquer coisa que exija PostZen ou API paga — nada aqui paga nada. `ig-humanizer` descartado junto com `ig-human` pelo mesmo motivo.
- **Adicionado em 05/12/2026:** as 4 sub-skills que faltavam do `instagram-skills` — `hashtags` (3–5 tags por post, nicho/média/ampla), `extrator-ganchos` (engenheiraria reversa de ganchos virais, 10 fórmulas IG1–IG10), `audiencia` (leitura do nicho a partir de dados reais — onde o original pedia Apify, usa `instagram-cli` + busca na web, NUNCA token pago) e `reaproveitamento` (1 peça vira semana de reels/carrosséis). Total do hub: 13 sub-skills (7 originais + 2 de pesquisa + 4 novas).
- **Hashtags:** Instagram limita a 5 por post (dez/2025). A MiMi usa no máximo 5, e toda legenda termina com os 4 links da regra 12.

## 2. Sub-skills (ler só a do que vai fazer)

| Sub-skill | Arquivo | O que faz | Scripts |
|---|---|---|---|
| **legenda** | `instagram-claude/legenda/SKILL.md` | Legenda que sobrevive ao corte de 125 caracteres + lint | `legenda/caption.py` |
| **carrossel** | `instagram-claude/carrossel/SKILL.md` | Carrossel 6–10 slides, 1 ideia por slide, capa que ganha o deslize | — (construtores em `carrossel-*`) |
| **stories** | `instagram-claude/stories/SKILL.md` | Stories diários 3–7 frames, 1 ideia por frame, o pedido no frame 4 | — |
| **reels** | `instagram-claude/reels/SKILL.md` | Reel 15–45 s: gancho em 2 s, roteiro, beat sheet | `reels/hookscore.py`, `reels/beats.py`, `reels/hooks.json` (26 fórmulas) |
| **viral** | `instagram-claude/viral/SKILL.md` | Pesquisa mensal do que está funcionando (múltiplo de outlier, não views brutos) + swipe file | `viral/swipe.py` |
| **pesquisa-reels-virais** | `instagram-claude/pesquisa-reels-virais/SKILL.md` | Pesquisa de reels virais — regra 5X (700 mil views + 5x seguidores), assistir frame a frame, transcrever áudio, escrever a versão MiMi (método Ava Yuergens, adaptado de `w-avw/instagram-viral-reels-research-claude-skill`, 19★ MIT; sem login, sem API paga, sem baixar MP4 de terceiros) | — |
| **pesquisa-outliers** | `instagram-claude/pesquisa-outliers/SKILL.md` | Método de pesquisa em 3 frentes — outliers da conta (baseline por mediana), mineração de comentários, descoberta de tendências — com `instagram-cli` + `browser.search` (adaptado de `ScrapeCreators/social-media-research-skills`, 8.883★ MIT; pacote e API paga NÃO usados) | — |
| **plano** | `instagram-claude/plano/SKILL.md` | Plano da semana: o que postar, formato, gancho, horário | — (grade em `plano-postagem`) |
| **perfil** | `instagram-claude/perfil/SKILL.md` | Auditoria do perfil (foto, bio, link, grade, fixados) + leitura de audiência | — |
| **hashtags** | `instagram-claude/hashtags/SKILL.md` | 3–5 hashtags por post, dimensionadas nicho/média/ampla, girando por tema | `hashtags/references/sourcing-tactics.md` |
| **extrator-ganchos** | `instagram-claude/extrator-ganchos/SKILL.md` | Engenharia reversa do gancho de um post viral: fórmula IG1–IG10, por que funcionou, modelo em branco | `extrator-ganchos/references/formulas-ganchos.md`, `classification-rules.md`, `examples.md` |
| **audiencia** | `instagram-claude/audiencia/SKILL.md` | Pulso do nicho, leitura de perfil e benchmark — via `instagram-cli` + busca na web, nunca token pago | — |
| **reaproveitamento** | `instagram-claude/reaproveitamento/SKILL.md` | 1 peça vira semana de reels/carrosséis, com novo gancho por formato | — |

## 3. Operação (o que o original fazia via API, a MiMi faz via instagram-cli)

| Original (`ig_api.py`) | Equivalente MiMi |
|---|---|
| `get_profile` / `get_media --limit` | `instagram-cli` — ler perfil/posts (ver conector Instagram) |
| `create_container` + `check_status` + `publish_media` | `instagram-cli post-feed --file ...` (feed) / `post-story` / `post-reel` |
| `publish_carousel --media-urls` | `post-feed` com `--file` repetido por slide (NÃO `--files`) |
| `publish_reel --video-url --thumb-offset` | `post-reel` com `--cover` (1× por MP4) |
| `publishing_limit` / `check_status` | Limite diário ~100 posts API/24h; 429 = esperar ou ir pelo navegador (ordem do dono, 02/12) |
| `get_account_insights` / `get_media_insights` | Insights pelo conector Instagram ou Meta Ads |
| `get_conversations` / `send_dm` | **Não usado** — DM manual |

## 4. Regras de uso

1. Antes de escrever qualquer peça: `catalogo-perfumes` (dados reais) + `postados` (não repetir) + `regras-de-ouro`.
2. Legenda/carrossel/story/reel: ler a sub-skill correspondente — só ela.
3. Toda peça passa no `qc` (0 falhas) e espera a aprovação do dono antes de ir ao ar.
4. Registrar em `POSTADOS.json` + `.md` depois de postar/agendar.

Ver também: `master-instagram` (sub-master do ramo Instagram), `instagram-marketing-perfumes` (equipe de marketing da MiMi), `plano-postagem` (horários e grade), `ganchos-virais` (banco de 33 ganchos), `mcps-instagram` (MCPs de Instagram documentados — nenhum instalado).

## Enriquecimento operacional (13/12/2026)

**Procedimento (hub, não enciclopédia):**
1. Antes de escrever: `catalogo-perfumes` + `postados` + `regras-de-ouro`; depois ler só a sub-skill do que vai fazer (legenda, carrossel, stories, reels, plano...).
2. Adaptar, não transplantar: o que o original fazia com token/URL pública aqui é `instagram-cli` com arquivo local; o que pedia "comment a keyword" aqui é salvar/marcar amiga/WhatsApp.
3. Peça pronta → QC 0 falhas → aprovação do dono/marcador → publicar ou agendar pelo caminho único do slot (nunca os dois).
4. Stories vão pelo cron com marcador (não agendam; figurinha é só no app, pelo dono); feed agenda com `--publish-at`; reel com `--cover`.
5. Depois de postar/agendar: registrar em POSTADOS (JSON + MD) e fechar o slot.

**Exemplo da casa:** comandos 30 (v5), 31/32 (Tweet) e 44/73/110 (reel) de `comandos-muse-mimi` só viram peça passando por este hub: sub-skill certa, dado do catálogo, anti-repetição e trava. O diagnóstico 101 (Tweet repetido 9x em 7 dias, 0 saves/comentários em 30 dias) é o que as sub-skills de legenda/gancho existem para corrigir — medindo, não achando.

**Erros registrados a evitar:** ressuscitar `ig_api.py`/token em `.env`; resposta automática de DM/comentário (a MiMi responde manual); humanizador genérico no lugar da voz da Fabiana; `--files` no lugar de `--file` repetido; `--retries` em publicação; mais de 5 hashtags; legenda sem os 4 links da regra 12.

**Critério de aceite/QC:** sub-skill dona seguida, regras da casa por cima do original, QC aprovado, trava respeitada e POSTADOS atualizado. Publicou sem marcador ou sem registro = processo reprovado, mesmo se o post ficou bonito.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
