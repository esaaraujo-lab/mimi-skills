---
name: design-frontend
display_name: Front-end Loja MiMi
description: Direção de arte para o front-end da loja MAISON de MiMi (fabiana.eu.org) — landing, páginas de perfume e banners do site, com tokens P01–P12 e tipografia da marca. Use quando for criar ou reformular qualquer página da loja. Não desenha o Instagram — para posts, ver design-canvas e mimi-criativos.
---

# Design de Front-end — MAISON de MiMi (fabiana.eu.org)

> Fonte adaptada: `frontend-design` (Anthropic Skills, pacote externo 2026-12-09).
> Auditoria de segurança: LIBERADA. Leia antes: `mimi-criativos/BRAND-CONTEXT.md`
> (regras 0–12), `sistema-cores-60-30-10/SKILL.md` (paletas P01–P12) e
> `catalogo-perfumes/SKILL.md` (dados verificados dos produtos).

## O que é

Direção de arte para o site da loja — landing, página de perfume, catálogo,
banners do site. Postura da fonte: diretor de arte de estúdio, não template —
escolhas deliberadas e opinativas de paleta, tipografia e layout, específicas
para este briefing. O cliente (o dono) já rejeitou propostas genéricas.

**Antes de desenhar:** fixar o assunto concreto — que produto/página, para quem,
qual o trabalho principal da página (vender um perfume? apresentar a loja?
levar ao WhatsApp?). Se o briefing não disser, propor um e confirmar.

## Sistema de tokens MiMi (fonte da verdade — não inventar)

Base fixa, derivada de `sistema-cores-60-30-10` (P01 é a padrão; rotação P01–P12
por página/campanha, sem repetir a paleta da página vizinha sem motivo):

| Token | Valor | Uso |
|---|---|---|
| `--mimi-azul` (60%) | `#1A2E5A` | Fundo/base, cabeçalho, seções principais |
| `--mimi-azul-profundo` | `#12203F` | Boa noite / seções escuras |
| `--mimi-creme` (30%) | `#F5EFE3` | Blocos, cartões, faixas |
| `--mimi-creme-texto` | `#FFF8EC` | Texto sobre azul |
| `--mimi-dourado` (10%) | `#CBAD51` | Rótulos, filetes, CTAs, rodapé "MAISON de MiMi" |
| `--mimi-terracota` | `#A34A28` | Destaque alternativo onde indicado |
| `--mimi-branco-quente` | `#FAF6EF` | Superfícies claras |

**Tipografia:** no máximo 2 famílias — **serifada para display/títulos**
(padrão J'adore) + sans limpa para corpo. Escala com pesos e entrelinhas
intencionais; corpo com linha < 80 caracteres; serifada aceita linha um pouco
mais longa e entrelinha maior. **Nunca:** acentuar uma só palavra do título
(itálico/negrito/cor diferente), rótulos todos em caixa alta, rótulo
desnecessário acima do conteúdo, marcadores numerados (01/02/03) se o conteúdo
não for sequência de fato, "→" em todo link, strings "A · B · C" como decoração.

**Anti-defaults da fonte (não gastar a liberdade com o genérico):** fundo creme
#F4F1EA + serifada + terracota #D97757; fundo quase-preto + verde-ácido;
layout de jornal com filetes e zero raio; kit de cards SaaS idênticos com a
mesma sombra; eyebrow em caixa alta com tracking em todo título. Onde o
briefing fixar uma direção, ela vence — inclusive se for um desses looks.

## Princípios (adaptados da fonte)

- **O herói primeiro:** abrir com a coisa mais característica do assunto — a
 foto real do perfume, o frasco em destaque, a sensação que ele causa. Nunca
 o tratamento padrão "número grande + selo + gradiente" sem motivo.
- **A tipografia carrega a personalidade:** o tratamento do tipo é parte ativa
 do design, não veículo neutro.
- **Estrutura é informação:** bordas, divisórias, numeração e rótulos codificam
 informação útil — não decoram.
- **Movimento com parcimônia:** um momento orquestrado (ex.: revelação do
 herói no carregamento), nunca fade-and-slide-up em cada seção nem hover em
 cada card. Movimento que responde a uma ação (abrir, expandir, confirmar) é
 bem-vindo. Respeitar `prefers-reduced-motion`.
- **Qualidade mínima sem anúncio:** responsivo até o celular, foco de teclado
 visível, contraste acessível (4.5:1 texto normal, 3:1 texto grande),
 paleta harmoniosa.

## Processo: planejar, revisar, construir, criticar (da fonte)

1. **Plano curto:** tokens (4–6 hex nomeados — os da tabela acima), tipos e
 papéis, conceito de layout (prosa de uma frase + wireframe ASCII; alinhamento
 definido), princípios do que torna a página única.
2. **Revisar o plano contra o briefing:** se alguma parte soa como o padrão
 genérico que sairia para qualquer loja parecida, revisar e dizer o que mudou
 e por quê — antes de escrever código.
3. **Construir** seguindo o plano revisado; cuidar da especificidade dos
 seletores CSS (evitar classes que se anulam, ex.: `.section` vs `.cta`).
4. **Criticar o próprio trabalho** (screenshot quando possível): gastar a
 ousadia num só lugar memorável; o resto, quieto e disciplinado; cortar
 qualquer decoração que não sirva ao briefing. Regra da Chanel: antes de
 sair, tirar um acessório.

## Escrita na interface (da fonte, com regras MiMi)

- Palavras existem para facilitar o uso, não para decorar. Escrever do ponto
 de vista de quem compra, em linguagem simples, voz ativa, tom conversacional,
 sem filler. Cada elemento faz exatamente um trabalho.
- **Regras MiMi que valem por cima:** nunca nome de marca designer em post/página
 de Brand Collection; nunca "comenta X que eu te mando"; **preço só quando em
 estoque** — sem estoque, sem preço em lugar nenhum, CTA "chama no DM ou no
 WhatsApp (11) 95854-6078"; notas, ml e preço só do catálogo verificado
 (`catalogo-perfumes`) — ausente = "não informado"; nunca prometer fixação
 absoluta ("dura 48h garantido") — falar da experiência sensorial e da família
 olfativa; vender o que o perfume CAUSA, não o frasco.
- CTA diz exatamente o que acontece: "Chamar no WhatsApp", não "Enviar". O
 mesmo nome de ação no fluxo inteiro (o botão "Comprar" gera "Comprado", não
 outra palavra). Erro explica o que houve e como resolver, sem pedir desculpa
 e sem ser vago. Tela vazia é convite para agir.
- **4 links em toda página/postagem:** Instagram https://www.instagram.com/maison.demimi,
 loja https://fabiana.eu.org, Marketplace https://www.facebook.com/marketplace/profile/100008582951979/,
 Facebook https://www.facebook.com/mimi.mimostore — nesta ordem, sem trocar,
 encurtar ou omitir.

## Páginas da loja — mapa

| Página | Herói | Paleta sugerida | Observação |
|---|---|---|---|
| Landing / home | Foto real do perfume em destaque + sensação que ele causa | P01 azul forte | 1 CTA por viewport; foto real, nunca render genérico |
| Página de perfume | Frasco inteiro e legível, notas TOPO/CORAÇÃO/FUNDO | P02 bege J'adore (padrão de foto com perfume) | Preço só se em estoque; sem estoque, CTA WhatsApp/DM |
| Catálogo / grade | Grade de produtos, filtro por família/estoque | P01 | Sem preço em card de esgotado |
| Lançamento | Bloco de cor + frasco monumental | P09 preto+dourado / P11 cobalto+dourado | Tom luxuoso, noturno |
| Banner do site | Ver `ui-ux-mimi` (banners) | Paleta da campanha | 1 CTA, zona segura central 70–80% |

## Limitações

- Só direção de arte e front-end da loja. Não cobre Instagram (ver
 `design-canvas`, `mimi-criativos`), nem foto de produto (`foto-produto`),
 nem geração de imagem (`imagem-python`, `imagem-ia`).
- Não publica nada sozinho: todo rascunho espera aprovação do dono.
- Não inventa copy de produto: notas, ml, preço e estoque vêm do catálogo.
- A fonte original é agnóstica de stack; a loja usa o que já existe em
 fabiana.eu.org — não trocar stack por causa desta skill.

## O que ficou de fora da fonte original e por quê

- **Exemplos de "defaults de IA" com hex genéricos** (creme #F4F1EA, terracota
 #D97757, quase-preto #0B0B0B): mantidos só como anti-exemplos — os tokens
 MiMi os substituem.
- **"Confirmar o assunto com o cliente" como pergunta aberta:** na MiMi o
 assunto é sempre um perfume do catálogo ou a loja — a confirmação é qual
 perfume/página, não qual negócio.
- **Ênfase em "cliente pagando por ponto de vista distinto":** cortada — o
 critério aqui é o olho do dono + QC, não retórica de estúdio.

## Skills relacionadas

- `ui-ux-mimi` — design system, tokens, banners, slides (a base sistemática)
- `sistema-cores-60-30-10` — paletas P01–P12 e rotação
- `catalogo-perfumes` — dados verificados (notas, ml, preço, estoque)
- `design-canvas` — peças estáticas (capas, posters) que alimentam o site
- `foto-produto` — fotos reais para o herói e as páginas
- `marca-mimi` — logo e identidade (não recriar logo aqui)
- `mimi-criativos` — BRAND-CONTEXT, regras 0–12

## Ver também / Combina com

- [sistema-cores-60-30-10](../sistema-cores-60-30-10/SKILL.md) — os tokens MiMi derivam das paletas P01–P12; P01 é a padrão e a rotação vale por página/campanha.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — notas, ml, preço e estoque de qualquer página de perfume vêm do catálogo verificado; ausente = "não informado".
- [marca-mimi](../marca-mimi/SKILL.md) — o logo oficial da loja não é recriado aqui; usa-se o arquivo e as regras de marca-mimi.
- [mimi-criativos](../mimi-criativos/SKILL.md) — o BRAND-CONTEXT (regras 0–12) vale por cima da direção de arte do site, como vale para os posts.
- [foto-produto](../foto-produto/SKILL.md) — o herói de cada página é a foto real do produto; a foto-produto fornece as tomadas do site.
- [copywriting](../copywriting/SKILL.md) — a escrita da interface (CTAs, erros, telas vazias) segue as regras de copy da MiMi: voz simples e ativa, sem prometer fixação absoluta.

## Enriquecimento operacional (13/12/2026)

**Procedimento (página da loja, do briefing ao ar):**
1. Fixar assunto concreto: qual página/produto, para quem, qual o trabalho principal (vender, apresentar, levar ao WhatsApp). Sem isso, propor e confirmar antes de desenhar.
2. Plano curto com tokens MiMi nomeados, papéis tipográficos e conceito de layout em uma frase; revisar o plano contra os anti-defaults — se serve para qualquer loja, refazer.
3. Construir com os dados do `catalogo-perfumes` (preço só em estoque, notas só do catálogo) e foto real no herói; um momento de movimento orquestrado, com `prefers-reduced-motion`.
4. Criticar com screenshot (desktop + celular): contraste, foco de teclado, alvo de toque, um só lugar memorável e o resto quieto.
5. Conferir os 4 links na ordem da regra 12 e testar a página (`teste-webapp`) antes de declarar pronta; nada publica sem aprovação do dono.

**Exemplo da casa:** página de perfume em P02 (padrão de foto com perfume) com frasco inteiro e legível e pirâmide TOPO/CORAÇÃO/FUNDO do catálogo; esgotado troca preço por CTA de aviso, como o Coco sem estoque (laranja/jasmim/baunilha) — a página vende a sensação sem inventar dado nem preço.

**Erros registrados a evitar:** template genérico creme+serifada+terracota ou kit SaaS de cards idênticos; eyebrow em caixa alta em todo título; fade-and-slide em cada seção; hex cru fora dos tokens; promessa de fixação absoluta; trocar a stack da loja por causa de skill externa.

**Critério de aceite/QC:** herói é a foto real e a sensação, tokens/tipografia da marca, responsivo até o celular, contraste acessível, dados batendo com o catálogo e teste registrado. Bonito no desktop e quebrado no celular = reprovado.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
