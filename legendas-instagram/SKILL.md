---
name: legendas-instagram
description: Legendas para o Instagram da MAISON de MiMi — texto legível e bonito em reels (legendas queimadas .ass) e em quadros desenhados (stop motion/carrossel): tamanhos mínimos, fontes, contraste, posição e o que não fazer.
---

# Legendas Instagram — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer referência externa. Nada é publicado sem aprovação do dono.

## O problema que criou esta skill (o dono, 03/12/2026)

No teste v6 do stop motion do Chance, "a legenda ficou muito pequena e difícil de ler, tem que ficar visível e visualmente bonita". O defeito concreto: a cena de notas tinha o texto fino (serifada regular) e pequeno — a linha "FUNDO · Almíscar, Íris, Cedro da Virgínia e Âmbar" encolhia até ~28 px num quadro de 720x1280 (2,2% da altura), sem nenhum contraste, direto sobre a foto. No celular não se lê. A regra que nasce daí: **texto que precisa ser lido nunca encolhe para caber — quebra de linha, ou encurta-se a frase; e texto nunca vai nu sobre a foto.**

## O sistema em 5 regras

1. **Tamanho mínimo absoluto (720x1280): corpo 40 px (3,1% da altura).** Abaixo disso, no celular, o texto some. Título 90–115 px (7–9% da altura). Rótulo/caps 44–56 px. CTA 44–52 px. A única exceção é a marca "MAISON de MiMi" no rodapé (26 px) — marca, não informação.
2. **Peso bold para tudo que precisa ser lido.** Serifada Bold (não Regular) no corpo; Poppins Bold nos ganchos, preço e CTA; itálico só em frase curta de marca (1 linha, ≥ 48 px). Peso fino some na compressão do Instagram — fontes bold são ~31% mais legíveis no celular (rendercut.io).
3. **Contraste sempre — texto nunca vai nu sobre a foto.** Um dos três dispositivos, um por cena: (a) **bloco amarelo #FFF3C6 atrás do texto** (técnica Edits, já aprovada — ver `carrossel-edits-tecnicas`); (b) **contorno escuro 3–4 px** ao redor de texto claro; (c) **faixa clara opaca** atrás do bloco de texto. Contraste mínimo 4,5:1 (WCAG AA); branco sobre preto chega a 21:1.
4. **Posição: o meio do quadro é do produto.** Texto só na faixa de cima (y 0–280) e na faixa de baixo (y 930–1160) do quadro 720x1280. Nada de texto sobre o frasco, nunca. Os 120 px do fundo são só da marca — a interface do Instagram (legenda e botões) cobre essa faixa.
5. **Pouco texto por cena.** Máx. 2 linhas por legenda queimada, 3 linhas por bloco desenhado (a cena de notas é a única exceção, com 4 linhas, porque é um cartão de referência e o GIF entra em loop). Máx. ~30 caracteres por linha em overlay, ~32–42 em legenda. Velocidade de leitura: ~21 caracteres/segundo — uma cena de 2 s (0.75x) só comporta ~40 caracteres lidos com calma; o loop do GIF compensa.

## Tamanhos — quadro 720x1280 (valores em px; em % da altura, para escalar a 1080x1920 multiplique por 1,5)

| Elemento | Tamanho | Peso | Uso |
|---|---|---|---|
| Título / hero | 90–115 (7–9%) | Serifada Regular ou Bold | Nome do perfume na capa |
| Corpo / notas | 44–56 (3,5–4,5%), **mín. 40** | **Serifada Bold** | Notas, frases, detalhe |
| Rótulo / caps | 44–56 | Serifada Regular + tracking | "AS NOTAS", "TOPO", "O QUE ELA CAUSA" |
| Gancho / preço / CTA | 44–52 | **Poppins Bold** | "Chama no WhatsApp", preço, gancho |
| Frase de marca (itálico) | 52–60, 1 linha | Serifada Bold Italic | "O cheiro da sorte que acompanha você" |
| Rodapé / marca | 26 (2%) | Serifada Regular + tracking | "MAISON de MiMi" — só marca |
| Legenda queimada (.ass) | **46 (3,6%)** | **Poppins Bold**, branco + contorno preto 3 px | Narração dos reels |

**Regra de ouro do tamanho:** se o texto não cabe na largura máxima (680 px a 720x1280) no tamanho mínimo, **quebra a linha** — nunca encolhe a fonte abaixo do mínimo. Linha longa demais vira duas linhas; duas linhas demais viram texto mais curto (sem inventar nem cortar dado do catálogo — no caso das notas, quebrar "FUNDO · Almíscar, Íris, / Cedro da Virgínia e Âmbar" em duas linhas).

## Fontes da MiMi (só estas duas famílias por peça — no máx. 2)

| Família | Arquivo | Uso |
|---|---|---|
| **Noto Serif Display Bold** | `/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf` | Corpo, notas, títulos (elegância da marca + legibilidade) |
| Noto Serif Display Regular | `.../NotoSerifDisplay-Regular.ttf` | Título grande (≥ 90 px) e rótulos com tracking |
| Noto Serif Display Bold Italic | `.../NotoSerifDisplay-BoldItalic.ttf` | Frase de marca (1 linha) |
| **Poppins Bold** | `~/workspace/qc/gerados/edits-tecnicas-jadore/fonts/Poppins-Bold.ttf` | Gancho, preço, CTA, legenda queimada |
| Poppins Regular | `.../Poppins-Regular.ttf` | Detalhes pequenos (ml, fixação — nunca abaixo de 40 px) |

Altura de linha 1,3–1,35×. Tracking 6–10 px nos rótulos em caixa alta.

## Cores

- Texto: marrom-escuro **#2E2118** (sobre bege claro — só onde o bege for secundária/padrão J'adore) ou branco **#FFFFFF** (com contorno preto, sobre foto ou sobre o azul forte escuro #1A2E5A).
- Dourado **#6D572B**: só rótulos e filetes.
- Destaque: bloco amarelo **#FFF3C6** atrás do texto (nunca amarelo como cor de texto — ilegível sobre o bege). **Revalidar sobre o azul escuro (o dono, 05/12/2026): marrom-sobre-bege e bloco amarelo #FFF3C6 foram definidos sobre bege claro e precisam de teste de contraste sobre o azul forte escuro #1A2E5A (base 60-30-10) antes de usar.**
- Amarelo vivo (estilo karaoke/viral) só no destaque de palavra em legenda queimada, nunca no texto editorial da marca.

## Contraste — os 3 dispositivos (e o que NÃO é colagem)

- **Bloco amarelo #FFF3C6:** retângulo arredondado atrás do texto, padding 12–16 px, raio 14–18 px. É a técnica Edits aprovada pelo dono (02/12/2026). O bloco fica atrás do TEXTO, não atrás da FOTO — a foto continua full-bleed em todo o resto do quadro. Isso **não** é colagem (Regra nº 2): colagem é colar a foto num fundo ou sobre um fundo desfocado dela mesma; um bloco de cor sólida atrás de uma linha de texto é destaque tipográfico.
- **Contorno (stroke):** texto claro com contorno escuro de 3–4 px (a 720x1280). No Pillow: `stroke_width` + `stroke_fill`. No .ass: `Outline=3`, `BorderStyle=1`.
- **Faixa clara opaca:** faixa de cor sólida (creme #FFF8EC, opacidade ~85%) atrás de um bloco de texto, cobrindo só a caixa do texto + padding. Nunca faixa com blur, nunca gradiente sobre a foto.

## Posição — zonas do quadro 720x1280

```
y 0–280    FAIXA DE CIMA — título, rótulo, 1ª linha de notas
y 280–930  MEIO — SÓ O PRODUTO. Nenhum texto aqui, nunca.
y 930–1160 FAIXA DE BAIXO — notas (resto), frase, CTA
y 1160–1280 FUNDO — só a marca "MAISON de MiMi" (a UI do Instagram cobre)
Margem lateral: texto dentro de x 20–700 (largura máx. 680 px);
lado direito com 60 px livres (botões de curtir/comentar).
```

Área segura (Instagram Reels, 1080x1920: topo morto 210, base morta 310, direita 84 → a 720x1280: topo 140, base 207, direita 56). A faixa de baixo da MiMi (até y 1160) respeita a base morta com folga para o texto de informação; a marca no rodapé (y 1218) fica na zona coberta de propósito — é marca, não informação.

## Os 4 estilos que funcionam no Instagram (referências)

| Estilo | Como é | Quando usar na MiMi |
|---|---|---|
| **Editorial serifado** (o da marca) | Serifada bold marrom sobre bege (só onde o bege for secundária/J'adore) ou branca sobre azul forte escuro #1A2E5A, rótulo dourado com tracking, filete | Carrossel, stop motion, cards — o padrão MiMi |
| **Karaoke / palavra por palavra** | Sans bold branco + contorno preto, palavra falada em destaque (amarelo/dourado), 1–3 palavras por vez, terço do meio | Reels narrados (legenda queimada .ass com `\k`) |
| **Bloco de destaque** | Texto bold sobre bloco amarelo #FFF3C6 | Gancho, preço, CTA, frase curta |
| **Negrito com contorno** | Sans bold branco + contorno preto 3–4 px, sem caixa | Legenda queimada sobre vídeo com movimento |

O que os criadores repetem (ver Fontes): fonte grande e legível, texto parado (não perseguir o texto na tela), texto nas zonas seguras, e legenda sempre — boa parte assiste sem som.

## Legenda queimada (.ass) — reels narrados

Estilo MiMi (a aplicar em `~/workspace/tools/reels-mimi/gerar_reel.py`, função que gera o .ass — **pendente: o estilo atual ainda é `Noto Sans, 26 px`, que é o tamanho que reprovou aqui**):

```
PlayResX: 720, PlayResY: 1280
Style: MiMi,Poppins Bold,46,&H00FFFFFF,&H00FFD700,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,2,20,20,160,1
```

- Fonte **Poppins Bold 46 px**, branca, contorno preto 3 px (`Outline=3`), sem sombra, centralizada embaixo (`Alignment=2`), margens 20, `MarginV=160` — acima de ~200 a legenda some no libass deste build (limitação registrada na skill `reels-transicoes`).
- 1–2 linhas por bloco, máx. 32 caracteres/linha, janela da legenda = passo (duração − transição).
- Karaoke (palavra por palavra): um `Dialogue` por grupo com `\k` antes de cada palavra; a palavra falada vai na cor de destaque (dourado/amarelo), o resto em branco. Transcrição com timestamps por palavra (Whisper `word_timestamps=True`) — ver o guia wordcaps (Fontes).

## Texto desenhado (Pillow) — stop motion e carrossel

- Implementação em `~/workspace/tools/stop-motion/gerar_stopmotion.py` (`desenhar_cena`): a foto é UMA e fixa; só o texto muda por cena (Regra nº 4).
- Nunca encolher abaixo do mínimo: `_ajustar_fonte` tem piso de 40 px para corpo; linha longa usa `_quebrar` (quebra por palavra em até 2 linhas).
- Bloco amarelo: `_bloco_amarelo` (rounded_rectangle, #FFF3C6, padding 14, raio 16) atrás de frase curta, CTA e detalhe.
- Cena de notas (o caso que criou a skill): cabeçalho + TOPO na faixa de cima; CORAÇÃO + FUNDO (com quebra) na faixa de baixo; sem a linha de rodapé "Unissex · EDP …" (ml/fixação vivem na cena de detalhe — nada de informação se perde, só muda de cena).

## O que NÃO fazer

- Texto fino (Regular/Italic leve) pequeno sobre foto — o defeito do v6.
- Encolher a fonte para caber a linha — quebrar a linha em vez disso.
- Texto sobre o frasco, sobre a caixa, ou no meio do quadro.
- Texto amarelo/dourado como cor de texto sobre bege (só como bloco atrás ou destaque de palavra) — revalidar sobre o azul #1A2E5A.
- Mais de 2 famílias de fonte por peça; mais de 3 linhas por bloco (fora a cena de notas).
- Texto em movimento (Regra nº 4): a legenda acompanha a cena, não desliza — no stop motion o texto só troca no corte; no reel a legenda fica parada no lugar.
- Fundo desfocado da própria foto atrás do texto — é colagem (Regra nº 2). O contraste vem do bloco sólido, do contorno ou da faixa opaca — nunca de blur.
- Legenda queimada fina e pequena (o .ass antigo de 26 px) — trocar pelo estilo acima.

## Fontes (pesquisa 03/12/2026)

| Fonte | O que trouxe |
|---|---|
| [AI-Editer — `skills/creative/typography.md` (GitHub, licença não verificada)](https://github.com/tanncsn00/ai-editer/blob/HEAD/skills/creative/typography.md) | Tabela de tamanhos (título 60–90, corpo 40–60, legenda 42+ a 1080p), máx. 32–42 caracteres/linha, 2 linhas por legenda, contraste 4,5:1 (7:1 ótimo), safe zones por plataforma (Reels 996x1400, topo morto 210, base 310), 1–2 famílias por vídeo. Convertido pela Regra de Ouro para `~/workspace/tools/pdf-to-md/converted/typography.md` |
| [videotto — karaoke captions](https://www.videotto.com/blog/how-to-make-word-by-word-karaoke-captions) | Palavra por palavra: 3–4 palavras/linha, terço do meio, bold + contorno 4–6 px, 60–90 px/linha a 1080x1920, uma cor de destaque |
| [Kapwing — estilos de legenda CapCut](https://www.Kapwing.com/resources/how-to-get-capcut-caption-styles-and-best-alternatives/) | 3 estilos: negrito com contorno, caixa de cor sólida, negrito + destaque da palavra ativa; zonas seguras |
| [rendercut — fontes para legenda no celular](https://rendercut.io/best-fonts-for-video-captions-on-mobile) | Bold 31% mais legível no celular; 7–9% da altura do quadro; Montserrat/Poppins/Inter; contorno 2–4 px |
| [blitzcut — legendas profissionais](https://blitzcutai.com/blog/how-to-make-captions-look-professional) | Sans bold, branco padrão, amarelo secundário, contorno 3–4 px, 7–10% da altura, centro-baixo na zona segura |
| [reloop — 12 fontes para legendas](https://reloop.so/blog/article/best-fonts-for-subtitles/) | Roboto/Montserrat/Poppins SemiBold; comparar no mesmo vídeo, no tamanho do celular |
| [wordcaps — palavra por palavra (guia)](https://paulvolk-mac.github.io/wordcaps/how-to-make-word-by-word-captions.html) | Whisper + ASS karaoke (`\k`) + FFmpeg, grátis; 1–3 palavras por vez; bold + contorno escuro 2–4 px |
| Instagram — [@kyliewetnight, reel DZxtpVYxX5X](https://www.instagram.com/reel/DZxtpVYxX5X/) | 5 pontos: fonte grande e legível, fontes recomendadas (Classic, Modern Bold, DM Sans), texto nas zonas seguras, texto parado, legenda sempre (acessibilidade) |
| Instagram — [@bizwithlaurelle, reel DayWgUPRFPo](https://www.instagram.com/reel/DayWgUPRFPo/) | Sistema de 3 fontes de marca: headline bold, fonte de apoio com contraste, fonte de legenda fácil de ler (CapCut) |
| Instagram — [@afonsomolina, reel DgL4DBhJ-J0](https://www.instagram.com/reel/DgL4DBhJ-J0/) (pt-BR) | Branco com contorno/sombra preto é o padrão — "aumenta o teu alcance" pela naturalidade |
| Instagram — [Sydney, reel DKAyz1EAfIf](https://www.instagram.com/reel/DKAyz1EAfIf/) | Legendas de narrador: branco e amarelo em negrito, feitas à mão no CapCut |

## Teste (03/12/2026)

**Teste v7 — texto legível (03/12/2026, pedido do dono: "a legenda ficou muito pequena e difícil de ler"):** regenerado com o sistema da skill nova `legendas-instagram` — notas em Serifada Bold 46–48 px (FUNDO quebrado em 2 linhas, sem encolher), frase da capa e CTA com bloco amarelo #FFF3C6, detalhe em Bold 84 px com bloco, causa em Bold Italic (quebra em 2 linhas, CTA abaixo do fim real da frase). No caminho, dois defeitos achados e corrigidos: a frase da capa não cabia em 1 linha nem no mínimo de 48 px (agora quebra em 2 linhas dentro de UM bloco) e o CTA cobria a 2ª linha da frase da causa (agora a posição do CTA é dinâmica). Arquivos em `~/workspace/tools/stop-motion/teste-chance-v7.*` (+ `teste-chance-v7-frames/`). Frames conferidos visualmente (1 por cena): texto legível no tamanho do celular, nada cortado, nada sobre o frasco, foto idêntica em todas as cenas (região da foto maxdiff 5/255, só ruído do encoder). O v6 fica preservado em `teste-chance.*` para comparar.
Ver também: `video-remotion` (legendas animadas palavra por palavra no reel, mesmo padrão de legibilidade).

## Enriquecimento operacional (13/12/2026)

### Dois trabalhos diferentes, não misturar
- **Texto na tela/queimada** (esta skill): legibilidade — tamanho, fonte, contraste, zona segura.
- **Legenda do post** (caption): gancho na 1ª linha (≤8 palavras, palavra-chave de busca nos ~125 caracteres), corpo voz Fabiana, preço/ml só em estoque, CTA permitido único, até 5 hashtags de nicho rotacionadas, 4 links na ordem. Critério em `copywriting`; comando 28/111 gera versões.

### Procedimento de texto na tela
1. Escrever curto antes de desenhar: máx. 2 linhas queimada / 3 bloco (notas 4), ~30 caracteres/linha overlay; cena de 2s comporta ~40 caracteres lidos (~21/s).
2. Aplicar pisos: corpo ≥40px a 720x1280 (×1,5 a 1080x1920), bold, um dispositivo de contraste (bloco #FFF3C6, contorno 3–4px, faixa opaca), zonas y 0–280 e 930–1160, meio do produto, direita livre para botões.
3. Não coube: quebrar linha; ainda não coube: encurtar frase sem cortar dado do catálogo (notas quebram em 2 linhas, não somem). Nunca encolher fonte, nunca texto nu sobre foto, nunca blur atrás (colagem).
4. Conferir no tamanho do celular, frame por cena: nada cortado, nada sobre frasco/rosto, CTA sem cobrir a linha anterior (posição dinâmica), .ass com PlayRes certo e MarginV=160.

### Exemplos
- Defeito que criou a skill: notas do Chance a ~28px fino sobre foto (v6) → v7 Serifada Bold 46–48px, FUNDO em 2 linhas, bloco amarelo no gancho/CTA.
- Reel narrado v2: legenda creme sem caixa preta, produto inteiro sem corte (`reels-narrados`); karaoke palavra por palavra só com timestamps reais (Whisper), 1–3 palavras por vez.

### Erros a evitar
- Amarelo/dourado como cor de texto sobre bege; >2 famílias por peça; texto deslizando/perseguindo a tela; legenda fina de 26px do .ass antigo.
- Caption com CTA proibido, marca designer, preço de esgotado ou bloco de 30 hashtags.

### Aceite
Texto lido no celular sem zoom, zonas respeitadas, caption com gancho+CTA+4 links conferidos.
