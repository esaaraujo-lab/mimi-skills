---
name: master-instagram
description: Sub-master do ramo Instagram da MAISON de MiMi — mapa ramificado de operação, escrita, tipos e medição do @maison.demimi; ler primeiro.
---

# SUB-MASTER — Instagram — MAISON de MiMi

**Mapa ramificado do ramo Instagram. Leia este arquivo primeiro quando for trabalhar no @maison.demimi; depois, só a sub-skill do que vai fazer. Ninguém lê o arquivo inteiro.**

- Criado em 05/12/2026, a pedido do dono (ramificação do master).
- Regra de manutenção: quando uma sub-skill nova nascer ou um tipo novo entrar no roll, acrescente 1 linha aqui.
- Fonte única das regras: `mimi-criativos/BRAND-CONTEXT.md` + `qc` — este sub-master só aponta.

## Como usar

1. **O que vou fazer?** Ache o ramo abaixo (operar → escrever → tipo → medir).
2. **Leia a skill do ramo** — só ela. Se ela apontar para outra, siga o ponteiro.
3. **Antes de criar qualquer peça:** `catalogo-perfumes` (dados reais) + `postados` (não repetir) + `regras-de-ouro`.

## Árvore

### 0 — Operação (publicar, agendar, limites)

- **instagram-claude** — `custom-skills/instagram-claude/SKILL.md` — **hub do pacote do Claude adaptado**: operação via API oficial (`instagram-cli`), com as 13 sub-skills abaixo. Usar: para qualquer trabalho no Instagram.
- **Conector Instagram** — `/opt/hatch/connectors/instagram/CONNECTOR.md` — `instagram-cli`: post-feed, post-story, post-reel, `--publish-at` (só feed; stories dão 400 "Meta One Required"). Conta @maison.demimi, account_id 17841443026980435.
- **postar_story.py / agendar_feed.py** — `~/workspace/tools/instagram-oficial/` — story (plano por padrão, `--publicar` publica) e agendamento de feed.
- **Limites (auditoria 27/12/2026):** cota de publicação do conector ~15/24h móvel; orçamento 12 API/dia, API só feed, stories/volume extra mobile/Business Suite. Detalhe e plano até 30/dia: **publicacao-alto-volume-mimi** — `custom-skills/publicacao-alto-volume-mimi/SKILL.md` (fila espaçada, polling, código Python/Cloudflare dry-run). `post-feed` usa `--file` repetido por slide; vídeos precisam de `--cover`; **nunca `--retries`**; após 429, fallback imediato sem retry.
- **Fallback navegador = página mobile como padrão (o dono, 24/12/2026 21:32, "Usar o mobile como padrão"):** quando a API bate limite, a rota padrão é a página mobile do Instagram logada no navegador da casa, antes do desktop. Teste 24/12: mobile carrega logado, perfil completo, menu Criar abre Postar/Story; o passo crítico é a seleção de arquivo, que não abre no automático — selecionar e postar é o passo a executar/confirmar, sem duplicar. Cliente Linux de terceiro e PWA Chrome foram testados e removidos no mesmo dia (sem tela/sem rede na VM); rota que fica: API oficial + mobile no navegador da casa.
- **Trava:** marcador de aprovação em `~/workspace/qc/aprovacoes/`; sem ele, o cron só prepara rascunho.

### 1 — Escrever (o método do Claude, adaptado)

- **instagram-claude/legenda** — `instagram-claude/legenda/SKILL.md` — legenda que sobrevive ao corte de 125 caracteres + lint (`caption.py`). Usar: escrever legenda.
- **instagram-claude/carrossel** — `instagram-claude/carrossel/SKILL.md` — carrossel 6–10 slides, 1 ideia por slide, capa que ganha o deslize. Usar: montar carrossel.
- **instagram-claude/stories** — `instagram-claude/stories/SKILL.md` — stories 3–7 frames, pedido no frame 4. Usar: planejar stories.
- **instagram-claude/reels** — `instagram-claude/reels/SKILL.md` — reel 15–45 s, gancho em 2 s, beat sheet (`hookscore.py`, `beats.py`, 26 fórmulas em `hooks.json`). Usar: roteiro de reel.
- **instagram-claude/viral** — `instagram-claude/viral/SKILL.md` — pesquisa mensal por múltiplo de outlier + swipe file (`swipe.py`). Usar: 1x/mês.
- **instagram-claude/pesquisa-reels-virais** — `instagram-claude/pesquisa-reels-virais/SKILL.md` — pesquisa de reels virais, regra 5X (700 mil views + 5x seguidores), assistir frame a frame, transcrever áudio, escrever a versão MiMi (método Ava Yuergens, de `w-avw/instagram-viral-reels-research-claude-skill`). Usar: buscar moldes de reel que já funcionaram.
- **instagram-claude/pesquisa-outliers** — `instagram-claude/pesquisa-outliers/SKILL.md` — método em 3 frentes: outliers da conta (baseline por mediana), mineração de comentários, descoberta de tendências — com `instagram-cli` + `browser.search` (de `ScrapeCreators/social-media-research-skills`, sem a API paga). Usar: pesquisa do nicho + briefing semanal de tendências.
- **instagram-claude/plano** — `instagram-claude/plano/SKILL.md` — plano da semana (tipo, ângulo, formato, gancho). Usar: planejar a semana.
- **instagram-claude/perfil** — `instagram-claude/perfil/SKILL.md` — auditoria do perfil (9 partes) + leitura de audiência. Usar: revisar o perfil.
- **instagram-claude/hashtags** — `instagram-claude/hashtags/SKILL.md` — 3–5 hashtags por post (nicho/média/ampla), girando por tema. Usar: fechar a legenda.
- **instagram-claude/extrator-ganchos** — `instagram-claude/extrator-ganchos/SKILL.md` — engenharia reversa do gancho de um post viral (10 fórmulas IG1–IG10) + modelo em branco. Usar: estudar um post que funcionou.
- **instagram-claude/audiencia** — `instagram-claude/audiencia/SKILL.md` — pulso do nicho, leitura de perfil e benchmark via `instagram-cli` + busca na web (nunca token pago). Usar: ler o nicho com dados reais.
- **instagram-claude/reaproveitamento** — `instagram-claude/reaproveitamento/SKILL.md` — 1 peça vira semana de reels/carrosséis, novo gancho por formato. Usar: reaproveitar conteúdo próprio.
- **instagram-marketing-perfumes** — `custom-skills/instagram-marketing-perfumes/SKILL.md` — equipe de marketing da MiMi (estrategista, copywriter, diretor de criação, conversão). Usar: roteiros, legendas, stories de venda.
- **copywriting** — `custom-skills/copywriting/SKILL.md` — copy de vendas na voz da Fabiana. Usar: escrever qualquer copy de venda.
- **copy-anuncios** — `custom-skills/copy-anuncios/SKILL.md` — copy de anúncio Meta/Instagram + compliance. Usar: criar anúncio pago.

### 2 — Tipos (o roll; o formato concreto de cada post)

- **carrossel-perfume-v5** (1) · **carrossel-sem-estoque** (8) · **carrossel-longo-10-slides** (39) · **carrossel-5-formatos** (19) · **carrossel-edits-tecnicas** (15) · **carrossel-fura-bolha** (14) — carrosséis por perfume.
- **mitos-verdades** (2) · **carrossel-verdade-mentira** (42) · **carrossel-conselhos** (3) · **curiosidades-perfumes** (10) — séries da Moça dos Perfumes.
- **series-tematicas** (36–38) · **novos-criativos** (20–27) · **formatos-pesquisados** (28–35) · **carrossel-prompts-ia** (41) — séries temáticas e novos formatos.
- **tweet** (9) · **tweet-emocional** (4) · **stories-tweet** (5) · **boa-noite-ritual** (40) · **carrossel-bom-dia** (43) · **boa-noite** (44) — tweet, stories, bom dia e boa noite.
- **reels-narrados** (6) · **reels-transicoes** (17) · **stop-motion** (18) · **gta-cinematico** (7) — vídeo e reels.
- **carrossel-relojoaria** (16) — outro canal (Facebook Relojoaria).

### 3 — Apoio (o que dizer e como medir)

- **ganchos-virais** — banco de 33 ganchos com prova + matriz aos 9 formatos. Usar: escolher o gancho (1 por post).
- **stories-validados** — catálogo das 66 stories já validadas, prontas em 720x1280 (`qc/stories/validados/`). Usar: antes de montar ou reutilizar qualquer story.
- **legendas-instagram** — sistema de texto legível (tamanhos mínimos, fontes, contraste, posição). Usar: qualquer texto sobre quadro/vídeo.
- **copy-cheiro-que-fica** — fórmula de legenda validada ("some vs fica").
- **viral-mundial** — 10 regras virais + 3 roteiros prontos.
- **vendas-alto-valor** — psicologia de venda (Cialdini, SPIN, Bónus Social).
- **ofertas-promocoes** — desenho de oferta, cupons, bundles, urgência (Bónus Social). Usar: criar oferta, cupom ou promoção.
- **lancamento** — lançamento de perfume/produto novo em 5 fases. Usar: lançar produto novo.
- **vendas-whatsapp** — venda por WhatsApp/DM na voz da Fabiana. Usar: vender no WhatsApp (11) 95854-6078.
- **crescimento-instagram** — diagnóstico de crescimento, SEO/MATCH, hashtags, engenharia reversa de viral. Usar: crescer o @maison.demimi.
- **comunidade-retencao** — rotina de engajamento, comunidade no feed, respostas na voz da Fabiana. Usar: reter e engajar a audiência.
- **funil-comentario-dm** — funil palavra-chave→DM, fechamento na DM, sorteio, collab (automação Fliqr não instalada). Usar: converter comentário em venda.
- **analytics-perfil** — framework METER, corte de vanity metrics, relatório com 3 recomendações. Usar: medir o perfil e decidir o próximo passo.
- **plano-postagem** — horários por tipo/dia + grade semanal modelo.
- **mcps-instagram** — `custom-skills/mcps-instagram/SKILL.md` — mapa dos 4 MCPs de Instagram mais avaliados (jindratilk keyless, mcpware, joinhackyard, adelaidasofia): o que cada um faz, o que exige, comando de instalação. **Nenhum instalado** — a MiMi publica pelo `instagram-cli`; o keyless é o único candidato a uso futuro, sem credencial. Usar: antes de avaliar ou propor qualquer MCP.
- **postados** — ponteiro para `POSTADOS.json` (não repetir; registrar depois de postar).
- **catalogo-perfumes** — dados reais dos 105 perfumes.

### 4 — Crons (quando cada coisa acontece)

- 8 diários MiMi (bom dia 07:20, stories 09:20/11:20/13:20/15:20/17:20/19:20, boa noite 22:00) + resumo-manhã + semana-mimi (domingos) + plano-mensal + reposição.
- Grades: `~/workspace/goals/postagens-di-rias-mimi-bom-dia-stories-e-boa-noite/files/PLANO-MENSAL-DEZEMBRO-2026.md` + `PLANO-MENSAL-JANEIRO-2027.md`.

Ver também: `skill-master/SKILL.md` (master geral), `master-criacao-imagem/SKILL.md` (sub-master de criação de imagem), `regras-de-ouro/SKILL.md` (índice de regras).

## Relacionadas

`plano-postagem` · `analytics-perfil` · `instagram-claude` · `mcps-instagram` — este sub-master só mapeia o ramo

## Enriquecimento operacional (13/12/2026)

**Procedimento de navegação (ler pouco, ler o certo):**
1. Classificar o pedido num ramo só: operar (publicar/agendar/limites), escrever (método), tipo (formato concreto) ou medir/apoio.
2. Ler só a skill do ramo; se ela apontar para outra, seguir o ponteiro — não abrir o ramo inteiro "por garantia" (economia de tokens é regra da casa).
3. Antes de qualquer peça, o trio fixo: `catalogo-perfumes` + `postados` + `regras-de-ouro`; formato concreto manda na estrutura, este mapa só roteia.
4. Publicação passa pela trava: marcador de aprovação por slot; sem marcador, rascunho. Agendar E deixar marcador gera duplicado — um caminho só por slot.
5. Skill/tipo novo nasceu → acrescentar 1 linha aqui na hora; mapa desatualizado roteia para o lugar errado.

**Exemplo da casa:** semana 14–20/12 aprovada como grade (62 de 64 slots com marcador, crons postando ao vivo, nada via publish-at) mostra o mapa em uso: tipo define a peça, operação define a trava, apoio define dado e anti-repetição. O duplicado Narciso Pink (12/12) é o erro que o passo 4 existe para impedir.

**Erros registrados a evitar:** tratar este sub-master como fonte de regra (fonte é BRAND-CONTEXT + `qc`); ler 13 sub-skills para escrever uma legenda; prometer agendamento de story ou figurinha pela API (400 Meta One / não existe na API); 429 tratado com espera de um dia quando a ordem é ir pelo navegador; retries em publicação.

**Critério de aceite/QC:** pedido roteado para uma skill dona, trio pré-criação conferido, trava de aprovação respeitada e registro em POSTADOS depois. Se o mapa não tem o ramo, o entregável é a linha nova no mapa + a skill dona, não improviso.

## Padrão de postagem aprovado (24/12/2026)

Ordem do dono: "Atualizar a skill com mais esse padrão" — padrão de
postagem aprovado por ele em 24/12, vale para sequência de stories e
peças aprovadas no chat:

- **Sequência de stories postada de uma única vez:** a sequência
 inteira vai ao ar numa tacada só, na ordem, sem fatiar em postagens
 separadas ao longo do dia.
- **Sem card de aprovação por story** quando ele já aprovou a peça no
 chat — a aprovação no chat é a trava cumprida; não gerar card por
 item. Se a ferramenta exigir aprovação, **atividades agrupadas num
 lote/card único** (regra 23/12: todas as atividades de uma só vez em
 um só card), nunca um card por story/arquivo.
- **Capas adaptadas para story** sem distorcer proporção nem cortar
 texto/frasco: adaptar com respiro/fundo da cena, conferir legível
 em 720x1280 antes de postar.
- **CTA no último story** da sequência (DM/WhatsApp), não repetido em
 cada story.
- **Registro em POSTADOS** ao final da sequência (peça, horário,
 fundo/cor usados na rotação), conferindo anti-duplicidade antes.
- **Exclusão:** gerados reprovados no QC dele são excluídos por ordem
 dele; fotos dele, peças já postadas e peças da grade aprovada nunca
 são excluídas.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
