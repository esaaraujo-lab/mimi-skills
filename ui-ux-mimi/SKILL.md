---
name: ui-ux-mimi
display_name: UI/UX MiMi
description: UI/UX da MAISON de MiMi a partir do ui-ux-pro-max — 51 estilos, paletas, pares de fontes, design system, slides e banners, TUDO filtrado pelas paletas P01–P12 e pela tipografia da marca. Use para qualquer decisão de interface da loja fabiana.eu.org, peça digital ou apresentação. Sem CLI, sem geração de logo por API de terceiros.
---

# UI/UX MiMi — MAISON de MiMi

> Fonte adaptada: `ui-ux-pro-max-skill` (pacote externo 2026-12-09) — sub-skills
> `ui-ux-pro-max`, `design`, `design-system`, `ui-styling`, `brand`, `slides`,
> `banner-design`. Auditoria de segurança: LIBERADA com ressalvas (ver § Avisos
> de segurança). Fonte canônica: `.claude/skills/` — `cli/assets/skills/` são
> duplicatas, usar SÓ `.claude/skills/`.
> Leia antes: `mimi-criativos/BRAND-CONTEXT.md` (regras 0–12),
> `sistema-cores-60-30-10/SKILL.md` (paletas P01–P12), `design-frontend/SKILL.md`.

## ⚠️ Avisos de segurança (da auditoria — inegociáveis)

1. **NÃO rodar o CLI `uipro init`** — baixa zip do GitHub sem checksum. Nada
 desta skill precisa de instalação: consultar os dados locais e escrever
 código/tokens à mão.
2. **NÃO usar `design/scripts/logo/generate.py`** (nem CIP/icon com chaves) —
 envia prompts para APIs de terceiros (Gemini, Atlas Cloud, MuAPI, UberLLM)
 com chaves. Logo da MiMi já existe (`marca-mimi`) e **não se recria logo
 aqui**. Ícones: usar SVG desenhado à mão ou os 105 ícones curados do banco
 local (`data/icons.csv`) — nunca gerar ícone por API.
3. **Scripts de busca locais são só leitura** (`scripts/search.py` — BM25 sobre
 CSVs locais, sem rede, sem envio de dados). Podem ser consultados a partir
 do caminho da fonte — nunca copiados para dentro da MiMi nem executados com
 `--persist` fora de um projeto autorizado (o `--persist` escreve arquivos).
4. **Nunca expor chaves, paths internos ou dados do projeto** em consultas,
 prompts ou saídas. Regra geral da fonte, mantida aqui.

## Regras da marca (valem por cima da fonte)

1. **Regra 0 — foto real como base.** Interface e peça que mostrem perfume usam
 a foto real do produto; nunca frasco gerado, nunca foto de banco de imagem.
2. **Paletas SÓ P01–P12** (`sistema-cores-60-30-10`); P01 é a padrão. Nunca
 repetir a mesma paleta em dois posts seguidos do mesmo formato; registrar a
 paleta usada em `POSTADOS.md`/`.json`. **Nunca usar paleta crua da fonte:**
 toda paleta externa passa pela tabela de correspondência abaixo.
3. **Tipografia MiMi:** display **serifada** (padrão J'adore) + corpo sans limpa;
 no máximo 2 famílias. Nada de fonte da fonte externa sem checar licença OFL
 e adequação ao luxo da marca.
4. **Sem nome de marca designer; sem "comenta X que eu te mando"; preço só
 quando em estoque** (sem estoque: sem preço, CTA "chama no DM ou no
 WhatsApp (11) 95854-6078"); notas/ml/preço só do catálogo verificado;
 nunca prometer fixação absoluta. **Voz da Fabiana** em primeira pessoa
 quando a peça falar. **Anti-repetição:** conferir `POSTADOS`.
5. **Metadados MiMi (Regra nº 3 do QC)** em toda imagem entregue; **nunca
 colagem (Regra nº 2)**; texto nunca dentro da imagem gerada — compor no
 builder (`imagem-python`, `legendas-instagram`).
6. **4 links** ao fim de toda postagem/página (Instagram, fabiana.eu.org,
 Marketplace, Facebook — nesta ordem).

## O que a fonte traz (resumo dos 7 sub-skills)

| Sub-skill original | O que é | Uso na MiMi |
|---|---|---|
| `ui-ux-pro-max` | Inteligência de UI/UX: 51 estilos ativos, 194 paletas de produto, 74 pares de fontes, 141 diretrizes de UX, 105 ícones, 20 presets GSAP, 25 tipos de gráfico, 23 stacks | Base de consulta — sempre filtrada pela tabela de correspondência |
| `design` | Roteador: marca, tokens, UI, logo, CIP, slides, banners, ícones, fotos sociais | Roteamento e banners/slides; **logo, CIP e ícones por API: VETADOS** (ver avisos) |
| `design-system` | Tokens em 3 camadas (primitivo → semântico → componente), CSS vars, slides com Chart.js | Tokens MiMi (§ Tokens) e slides de apresentação |
| `ui-styling` | shadcn/ui + Tailwind + canvas visual | Componentes e utilitários — com tokens MiMi, nunca com a paleta padrão do shadcn |
| `brand` | Voz, identidade visual, mensagens, assets, consistência | Voz da Fabiana + diretrizes; o `docs/brand-guidelines.md` da fonte é o `BRAND-CONTEXT.md` da MiMi |
| `slides` | Apresentações HTML estratégicas com Chart.js e copywriting | Decks internos / propostas — nunca post de Instagram |
| `banner-design` | Banners sociais, ads, herói do site, print — 22 estilos, zonas seguras | Banners da loja e do site; stories/posts seguem `design-canvas` |

## Tabela de correspondência — estilo externo → paleta MiMi

Regra: o estilo dá a **linguagem** (grade, ritmo, densidade); a paleta MiMi dá
a **cor**. Nunca importar a cor do estilo original. "Uso" indica onde o estilo
serve na MiMi; "Vetado" significa incompatível com o luxo da marca.

| Estilo externo (51 ativos) | Paleta MiMi | Uso na MiMi |
|---|---|---|
| Minimalism & Swiss Style | P01 azul forte | Landing, grade de catálogo, capas limpas |
| Editorial Grid / Magazine | P02 bege J'adore | Capa J'adore, páginas de perfume |
| Swiss Modernism 2.0 | P01 / P02 | Grade de catálogo, tabelas de notas |
| Exaggerated Minimalism | P02 | Capa de lançamento, bom dia |
| Dark Mode (OLED) | P09 preto+dourado | Lançamentos, noite, luxo (Nero) |
| Vibrant & Block-based | P04 vermelho sangue | Mentiras, urgência, lançamentos |
| Neubrutalism | P04 / P08 azul+coral | Verdade+mentira, CTA forte (com moderação) |
| Bento Box Grid | P01 | Grade da home, coleções |
| Accessible & Ethical | P01 / P05 rosa blush | Páginas e peças com contraste AA garantido |
| Inclusive Design | P01 / P05 | Textos legíveis, botões 44×44px |
| Organic Biophilic / Nature Distilled | P07 sálvia | Curiosidades, conselhos claros, dia |
| Biomimetic / Organic 2.0 | P07 / P10 areia+terracota | Guia de presente, verão |
| Retro-Futurism / Vintage Analog | P10 / P12 terracota+bege+preto | Outono, retrô comedido |
| Glassmorphism | P11 cobalto+dourado | Detalhes de UI, com parcimônia (nunca sobre foto de perfume) |
| Gradient Mesh / Aurora Evolved | P11 / P08 | Fundos de banner do site (nunca de post) |
| Kinetic Typography | P04 / P08 | Títulos de banner (texto em HTML, nunca na imagem) |
| Storytelling-Driven | P01 | Página de perfume, roteiro de lançamento |
| Hero-Centric Design | P01 / P09 | Landing com foto real do perfume |
| Conversion-Optimized | P01 | Página de perfume, CTA WhatsApp |
| Trust & Authority | P01 / P02 | Provas, avaliações, selos |
| Social Proof-Focused | P01 | Avaliações, depoimentos |
| Minimal & Direct | P01 / P02 | Checkout/contato, formulários |
| Feature-Rich Showcase | P01 | Página de coleção |
| Bauhaus | P12 | Peças gráficas comemorativas (raro) |
| E-Ink / Paper | P02 | Textos longos, guias |
| Dimensional Layering | P09 / P11 | Banners do site |
| Motion-Driven / Micro-interactions | P01 | Micro-interações da loja (um momento só, ver `design-frontend`) |
| Data-Dense / Executive / Financial Dashboard | P01 | Painel interno da loja (não é post) |
| Flat Design / Soft UI Evolution | P05 / P07 | Cartões claros, bom dia |
| Neumorphism / Claymorphism | P05 | Com moderação, só UI clara |
| 3D & Hyperrealism / 3D Product Preview | — | Só com foto real; nunca render de frasco inventado |
| Liquid Glass | P11 | Com parcimônia, só UI |

**VETADOS (incompatíveis com a marca):** Cyberpunk UI, Vaporwave, Y2K
Aesthetic, Pixel Art, HUD / Sci-Fi FUI, Gen Z Chaos / Maximalism, Anti-Polish /
Raw Aesthetic, Memphis Design, Chromatic Aberration / RGB Split, Parallax
Storytelling (em post), Voice-First Multimodal (sem uso na loja), Spatial UI
(VisionOS), Interactive Cursor Design (distrai da compra). Motivo: quebram o
tom luxuoso/misterioso da MiMi ou competem com o frasco.

## Pares de fontes (74 na fonte — filtro MiMi)

- **Display:** serifada (padrão J'adore) — títulos, nomes de perfume, frases.
- **Corpo:** sans limpa, base 16px, entrelinha 1.5, < 80 caracteres por linha.
- **Nunca:** mais de 2 famílias; texto < 12px no corpo; cinza sobre cinza;
 hex cru no componente (sempre token); fonte que imite marca designer.
- Pares externos só entram se houver equivalente OFL local e aprovação no QC
 visual; consultar `typography.csv` da fonte como catálogo, não como ordem.

## Tokens MiMi (3 camadas, padrão `design-system`)

```css
/* Primitivo — só paletas P01–P12 */
--mimi-azul: #1A2E5A; --mimi-azul-profundo: #12203F;
--mimi-creme: #F5EFE3; --mimi-creme-texto: #FFF8EC;
--mimi-dourado: #CBAD51; --mimi-terracota: #A34A28;
--mimi-branco-quente: #FAF6EF;
/* Semântico */
--color-primary: var(--mimi-azul);
--color-on-primary: var(--mimi-creme-texto);
--color-surface: var(--mimi-creme);
--color-accent: var(--mimi-dourado);
/* Componente */
--button-bg: var(--color-accent);
--button-fg: var(--mimi-azul);
--card-bg: var(--color-surface);
```

Nunca hex cru em componente — sempre `var`. Slides importam o CSS de tokens
e usam `var` exclusivamente (regra da fonte, mantida).

## Diretrizes de UX — prioridades (141 na fonte; as 10 categorias)

| Prioridade | Categoria | Regra MiMi resumida |
|---|---|---|
| 1 | Acessibilidade (CRÍTICO) | Contraste 4.5:1, alt text, navegação por teclado, aria-labels; nunca remover anel de foco |
| 2 | Toque e interação (CRÍTICO) | Alvo mín. 44×44px, espaçamento 8px+, feedback de carregamento |
| 3 | Performance (ALTO) | WebP/AVIF, lazy loading, CLS < 0.1; foto real otimizada, nunca pesada |
| 4 | Estilo (ALTO) | Coerência com a tabela de correspondência; ícones SVG, nunca emoji como ícone |
| 5 | Layout e responsivo (ALTO) | Mobile-first, sem rolagem horizontal, sem largura fixa em px |
| 6 | Tipografia e cor (MÉDIO) | Base 16px, entrelinha 1.5, tokens semânticos |
| 7 | Animação (MÉDIO) | Um momento orquestrado; respeitar reduced-motion; nunca animar width/height |
| 8 | Formulários e feedback (MÉDIO) | Rótulo visível, erro junto ao campo, texto de ajuda |
| 9 | Navegação (ALTO) | Voltar previsível, navegação inferior ≤ 5 itens, deep links |
| 10 | Gráficos e dados (BAIXO) | Legenda, tooltip, cor nunca como único meio |

Antes de entregar UI: checklist pré-entrega da fonte (`references/pro-rules.md`
no pacote original) — disciplina de ícone, feedback de interação, contraste
claro/escuro, safe-area e acessibilidade.

## Slides (apresentações — decks internos, nunca posts)

- Estrutura: estratégia do deck + arco de emoção (Duarte sparkline: "o que é"
 ↔ "o que poderia ser", quebras em 1/3 e 2/3) + layouts + tipografia +
 cor por emoção + Chart.js para gráficos (nunca barra só em CSS).
- Regras: importar tokens MiMi, `var` exclusivo, navegação por teclado/setas,
 barra de progresso, conteúdo centralizado, foco em persuasão/conversão.
- Fórmulas de copy da fonte (PAS, AIDA, FAB): usar só com copy real da MiMi —
 sem inventar dado de produto, sem promessa de fixação absoluta.
- **Não confundir com carrossel de Instagram:** slide aqui é apresentação HTML;
 carrossel de post é `carrossel-perfume-v5`, `carrossel-longo-10-slides`,
 `carrossel-5-formatos`.

## Banners (loja, site e ads)

Tamanhos (da fonte): Facebook capa 820×312; X header 1500×500; LinkedIn
1584×396; YouTube 2560×1440; IG story 1080×1920; IG post 1080×1080; Google Ads
retângulo 300×250, leaderboard 728×90; herói do site 1920×600–1080.
Regras: conteúdo crítico na zona central 70–80%; 1 CTA por banner
(inferior-direito, mín. 44px, verbo de ação); no máx. 2 fontes; corpo mín.
16px, título ≥ 32px; texto < 20% em ads (Meta penaliza); print 300 DPI, CMYK,
sangria 3–5mm. Estilos da fonte filtrados pela tabela de correspondência
(minimalista, tipografia ousada, gradiente, foto — só foto real —, geométrico,
editorial; nunca neon/cyberpunk, nunca colagem).
Fluxo: requisitos → direção de arte (2–3 opções) → HTML/CSS no tamanho exato →
exportar PNG no tamanho exato → apresentar lado a lado → iterar com o dono.
Saída: `assets/banners/{campanha}/{estilo}-{largura}x{altura}.png`.

## Consulta ao banco local (somente leitura)

```bash
# A partir do diretório da fonte (nunca instalar, nunca --persist sem projeto autorizado)
python3 scripts/search.py "<produto> <palavras-chave>" --design-system
python3 scripts/search.py "<termo>" --domain style|color|typography|ux|icons|chart|landing|product
python3 scripts/search.py "<termo>" --stack html-tailwind
```

Caminho-base: `~/workspace/pacote-skills-mimi/externas/2026-12-09/ui-ux-pro-max-skill/.claude/skills/ui-ux-pro-max/`
(servem também `design-system/scripts/search-slides.py` para slides e
`design/scripts/logo/search.py` para CONSULTA de estilos/cores — gerar logo
por ele é vetado, § Avisos). Se a busca voltar 0 resultados: tentar 1 vez com
consulta mais estreita; se continuar vazia, dizer explicitamente que a
recomendação veio dos padrões desta skill, não do banco — nunca apresentar
0 resultados como se fossem dados.

## Limitações

- É camada de **decisão e consulta**, não de execução: a peça final é
 `design-canvas` / `imagem-python`; o site é `design-frontend`; a foto é
 `foto-produto`.
- Não gera logo, CIP, mockup nem ícone por IA (vetado — APIs de terceiros).
- Não instala nada (`uipro init` vetado); não persiste design system sem
 autorização expressa do dono.
- O banco local (CSV) é catálogo de referência — as paletas e fontes que valem
 são as da MiMi; divergência resolve-se a favor da MiMi.

## O que ficou de fora da fonte original e por quê

- **`uipro init` / instalação do CLI:** vetado pela auditoria (download sem
 checksum). A skill usa os dados locais já auditados.
- **Logo, CIP e ícones por IA** (Gemini/Atlas/MuAPI/UberLLM com chaves):
 vetados — enviam prompts para terceiros; logo já existe (`marca-mimi`).
- **`cli/assets/skills/`:** duplicata de `.claude/skills/` — ignorada.
- **Paletas de produto (194) e estilos com cores próprias:** filtrados pela
 tabela de correspondência — só entra a linguagem, nunca a cor crua.
- **Stacks que a MiMi não usa** (React Native, Flutter, SwiftUI, JavaFX etc.):
 fora — a loja é web; consultar só `html-tailwind` quando fizer sentido.
- **GSAP presets (20) e motion complexa:** reduzidos a um momento orquestrado
 — o resto é decoração que a MiMi não usa.
- **"Perguntar ao usuário via AskUserQuestion"** como passo obrigatório: na
 MiMi, o dono aprova o rascunho final; perguntas intermediárias só quando
 bloqueiam a peça.

## Skills relacionadas

- `design-frontend` — direção de arte da loja (usa estes tokens)
- `design-canvas` — peças estáticas (capas, posters, banners de post)
- `sistema-cores-60-30-10` — paletas P01–P12 (fonte da verdade de cor)
- `marca-mimi` — logo e identidade (não recriar)
- `imagem-python` — execução das peças
- `mimi-criativos` — BRAND-CONTEXT, regras 0–12
- `qc` — Regras 0–4, aprovação final
- `postados` — conferir antes de criar (anti-repetição)

## Ver também / Combina com

- [sistema-cores-60-30-10](../sistema-cores-60-30-10/SKILL.md) — toda paleta externa passa pela tabela de correspondência e vira uma paleta P01–P12; a cor da MiMi vence a da fonte.
- [marca-mimi](../marca-mimi/SKILL.md) — logo e identidade já existem; esta skill consulta marca-mimi e nunca recria o logo.
- [mimi-criativos](../mimi-criativos/SKILL.md) — o BRAND-CONTEXT é o guia de marca desta skill; as regras 0–12 valem por cima dos 51 estilos da fonte.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — notas, ml e preço citados em qualquer interface vêm do catálogo verificado, nunca inventados.
- [foto-produto](../foto-produto/SKILL.md) — interface ou peça que mostre perfume usa a foto real; a foto-produto é a fonte das imagens.
- [carrossel-perfume-v5](../carrossel-perfume-v5/SKILL.md) — não confundir: slide aqui é apresentação HTML; carrossel de post é o carrossel-perfume-v5 — cada formato tem sua skill.
- [curiosidades-perfumes](../curiosidades-perfumes/SKILL.md) — o estilo Organic Biophilic/Nature Distilled (P07 sálvia) é a linguagem de UI das curiosidades e dos conselhos claros.
- [mitos-verdades](../mitos-verdades/SKILL.md) — os estilos Vibrant & Block-based (P04) e Neubrutalism são a linguagem de UI das séries verdade+mentira e dos CTAs fortes.
- [copywriting](../copywriting/SKILL.md) — as fórmulas de copy da fonte (PAS, AIDA, FAB) só entram com copy real da MiMi; o copywriting escreve os textos dos slides e banners.

## Enriquecimento operacional (13/12/2026)

**Procedimento de consulta (banco externo, decisão da casa):**
1. Nomear a decisão: estilo, token, banner, slide ou diretriz de UX — e a superfície (loja, peça digital, apresentação). Consulta sem decisão vira catálogo infinito.
2. Buscar no banco local somente leitura (sem instalar CLI, sem `--persist` sem projeto autorizado); 0 resultados → estreitar uma vez e, persistindo, declarar que a recomendação veio dos padrões desta skill.
3. Traduzir pela tabela de correspondência: o estilo dá a linguagem, a paleta P01–P12 dá a cor; estilo vetado não entra nem "adaptado".
4. Aplicar tokens em 3 camadas com `var` (nunca hex cru em componente), tipografia serifada + sans, no máximo 2 famílias.
5. Checklist pré-entrega: contraste, foco visível, alvo ≥44×44px, safe-area, foto real, dados do catálogo e anti-repetição quando for peça.

**Exemplo da casa:** grade de catálogo em Minimalism/Swiss com P01; lançamento em Dark Mode (OLED) traduzido para P09 preto+dourado (linguagem do Nero, cor da casa); verdade+mentira em Vibrant/Block-based com P04. Em nenhum caso a cor crua da fonte entra na peça.

**Erros registrados a evitar:** rodar `uipro init` (zip sem checksum) ou gerar logo/ícone por API de terceiros com chave; importar paleta/fonte da fonte sem passar pela correspondência e pela licença OFL; apresentar 0 resultados de busca como dado; slide de apresentação confundido com carrossel de Instagram; emoji como ícone.

**Critério de aceite/QC:** decisão rastreável (estilo → paleta MiMi → token), acessibilidade e toque conferidos, nenhum veto furado e nenhuma instalação feita. Divergência fonte × MiMi resolve a favor da MiMi, sempre.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
