---
name: tweet-fundo-fixo
description: Posts estilo Tweet da MAISON de MiMi — carrossel e story com fundo fixo (cor sólida) e medidas do formato. Casa única do layout Tweet: Tipo 1 (story 720x1280) e Tipo 2 (carrossel, 5 slides). Bolinha da Fabiana 10% maior, área de texto ampliada, rotação de fundos fortes e técnicas de colorir (60-30-10, 70-20-10, 50-30-20, monocromático, complementar, análogo).
---

# Tweet Fundo Fixo — MAISON de MiMi

**Casa única do layout dos posts estilo Tweet** (ordem do dono, 08/12/2026): carrossel e story com **fundo fixo** — uma cor sólida por post, sem foto de perfume no fundo, sem textura e sem gradiente — e com as **medidas do formato** registradas aqui. A skill `tweet` guarda o arquivo de conteúdo (13 cards Tipo 1 e 29 slides Tipo 2 transcritos + correções); o **como montar** (medidas, fundo, cor, texto) vive aqui. Em caso de divergência, vale esta skill para layout e cor.

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo dono para `~/workspace/qc/` são APROVADAS e são o padrão de referência.

## 1. O que é

Dois formatos, um só sistema de construção:

| | Tipo 1 — Stories Tweet com bolinha | Tipo 2 — Tweet simples / emocional |
|---|---|---|
| Função | **Vende** o perfume: foto, frase, notas e preço | **Acolhe**: uma frase emocional por slide, sem produto e sem preço |
| Formato | Story 720x1280 (9:16), JPEG | Carrossel feed 1080x1350 (4:5), JPEG, 5 slides |
| Fundo | Cor sólida fixa da rotação (§2) | Cor sólida fixa da rotação (§2) |
| Foto | Sim — recorte da foto real do perfume na bolinha dourada | Não — só o avatar da dona no cabeçalho |
| Texto | Frase principal + subfrase de notas + linha de preço | Uma frase emocional por slide; slide 5 é o fechamento |
| Preço/ml | Sempre visíveis no card | Nunca na arte |

**Fundo fixo** = o template é uma imagem só por post: fundo sólido + cabeçalho + divisor, reutilizado igual em todos os slides do post. O que muda de slide para slide é só a frase. Nunca foto de perfume no fundo, nunca textura, nunca gradiente, nunca foto desfocada atrás (isso é colagem — Regra nº 2, reprova no QC).

## 2. Rotação de fundos fortes (o dono, 08/12/2026)

> "Quero que os posts estilo Tweet sejam coloridos com fundo forte, branco preto azul marinho, vermelho sangue para não ficar um feedback tudo igual."

- **Rotação fixa, nesta ordem: branco → preto → azul-marinho → vermelho-sangue → branco…** Tons exatos:
 - **Branco: #FFFFFF** (o fundo antigo, medido).
 - **Preto: #000000** (preto puro).
 - **Azul-marinho: #1A2E5A** (o azul forte MiMi, mesmo da P01 do 60-30-10).
 - **Vermelho-sangue: #7A0E0E** (vermelho escuro; mesmo tom do P04 vermelho sangue do 60-30-10).
- **Nunca repetir a mesma cor em dois posts Tweet consecutivos** — Tipo 1 e Tipo 2 contam na MESMA sequência (o que o feed vê é "post Tweet", não o subtipo). Ao criar um post novo, conferir o fundo do último Tweet postado em POSTADOS.json/.md e pegar o próximo da rotação.
- **Contraste legível sempre:**
 - Fundo branco → texto azul-marinho bem escuro (#102030, medido).
 - Fundos escuros (preto, azul-marinho, vermelho-sangue) → texto principal **branco #FFFFFF**; "MAISON de MiMi" em branco; "@maison.demimi" em cinza claro (#C9CDD3); linha de preço (Tipo 1) e rodapé em cinza claro (#C9CDD3); linha horizontal do cabeçalho (Tipo 2) em cinza claro (#C9CDD3).
 - **Dourado #CBAD51** (bolinha, traço, acentos) permanece igual em todos os fundos.
- **Registrar o fundo usado junto com a peça em POSTADOS.json/.md** (mesmo padrão do registro de paleta do 60-30-10) e no log abaixo.
- **Vale para os próximos posts Tweet a partir de 08/12/2026. Os Tweet Tipo 2 já agendados desta semana (09–13/12) NÃO são reconstruídos — seguem no fundo branco antigo, salvo ordem do dono.**

### Registro de fundos usados (atualizar a cada post novo)

| Data | Post | Fundo | Técnica (§3) |
|---|---|---|---|
| 08/12/2026 17:20 | Tweet Tipo 2 (memória/cheiro) | Branco #FFFFFF (último do fundo antigo) | 60-30-10 |
| 08/12/2026 17:20 (novo) | Tweet Tipo 2 (presença) | Azul-marinho #1A2E5A | 60-30-10 |
| 09/12/2026 09:20 | Tweet Tipo 1 (Her) | Branco #FFFFFF | 60-30-10 |
| 09/12/2026 13:20 | Tweet Tipo 1 (Good Girl) | Preto #000000 | 60-30-10 |
| 09/12/2026 19:20 | Tweet Tipo 1 (Yara Rosa) | Azul-marinho #1A2E5A | 60-30-10 |
| 10/12/2026 07:20 | Tweet Tipo 1 (Mon Guerlain Bloom) | Azul-marinho #1A2E5A | 60-30-10 |
| 10/12/2026 09:20 | Tweet Tipo 1 (212 VIP Rosé) | Vermelho-sangue #7A0E0E | 50-30-20 |
| 10/12/2026 17:20 | Tweet Tipo 2 (força/superação) | Vermelho-sangue #7A0E0E | 60-30-10 |
| 10/12/2026 19:20 (rascunho) | Tweet Tipo 1 (Yara Rosa) | Branco #FFFFFF | 60-30-10 |
| — | *próximo Tweet novo* | **Vermelho-sangue #7A0E0E** (próximo da rotação) | — |

## 3. Técnicas de colorir — alternar por post

Não basta trocar o fundo: **a técnica de colorir também alterna** — nunca repetir a mesma combinação (cor de fundo + técnica) em dois Tweets consecutivos. Regra de ouro para texto sobre fundo sólido: o contraste manda mais que o matiz — texto claro sobre fundo escuro e texto escuro sobre fundo claro, sempre; o acento (dourado #CBAD51) só aparece em elementos pequenos (bolinha, traço, divisor), nunca em bloco de texto.

### 3.1 60-30-10 — o padrão (o dono, 05/12/2026)

60% cor dominante (o fundo), 30% cor secundária (texto secundário, cinza claro #C9CDD3 ou azul #102030), 10% destaque (dourado #CBAD51). **Uso padrão — vale para qualquer Tweet.** Ver `sistema-cores-60-30-10/SKILL.md` (12 paletas P01–P12).

### 3.2 70-20-10 — mais calmo

Mesma ideia com o fundo maior: 70% dominante, 20% secundária, 10% destaque. O fundo domina mais e o post fica mais sereno. **Usar quando a frase é longa ou o tom é de acolhimento calmo** (ex.: Tweet Tipo 2 de descanso, respiro, carinho). Fonte: variação consagrada do 60-30-10 (a mesma lógica, com mais cor dominante).

### 3.3 50-30-20 — mais vivo

50% dominante, 30% secundária, 20% destaque — o acento dourado cresce e o post fica mais vivo. **Usar em ganchos e posts de impacto** (ex.: slide 1 de um Tipo 2 forte, Tweet Tipo 1 de lançamento). Cuidado: o dourado em 20% não pode virar texto — continua só em bolinha, traço e divisor. Fonte: variação consagrada do 60-30-10 (acento maior = mais vivo).

### 3.4 Monocromático — premium e minimalista

Um só matiz em tons claros e escuros: ex. fundo azul-marinho #1A2E5A + texto azul bem claro (#DCE3F0) + divisor azul médio (#3A4A73) + dourado só na bolinha. Calmo, coeso e difícil de errar. **Usar em posts premium/minimalistas** (ex.: Nero, perfumes de R$300+). Exigência: diferença clara de luminosidade entre texto e fundo — texto quase branco sobre fundo escuro, nunca tom sobre tom.

### 3.5 Complementar — energia no acento

Cores opostas no círculo cromático (180°): o dourado #CBAD51 já é o acento complementar do azul-marinho — é por isso que a dupla azul-marinho + dourado funciona. **Usar o dourado como acento complementar do fundo** (bolinha, traço, divisor) e nunca inverter: o complementar não vira cor de texto em bloco, senão cansa a leitura. Em fundo vermelho-sangue, o dourado continua o acento (quente sobre quente, contraste por luminosidade).

### 3.6 Análogo — calmo e unificado

Matizes vizinhos no círculo (30–60°): ex. fundo azul-marinho + texto cinza-azulado claro + divisor azul médio. **Usar em séries de acolhimento** (vários Tweets seguidos no mesmo tom). Exigência: diferença clara de luminosidade entre texto e fundo, ou o texto some. Sem acento complementar, o post pode ficar monótono — o dourado em 10% quebra a monotonia.

### 3.7 Tríade — NÃO usar em texto sobre fundo sólido

Três matizes a 120° (ex.: vermelho, amarelo, azul) competem entre si e cansam a leitura quando os três estão fortes. **Não usar nos posts Tweet.** A tríade só vale para ilustração, nunca para texto em bloco sobre fundo sólido.

### Como escolher

| Situação | Técnica |
|---|---|
| Padrão, qualquer Tweet | 60-30-10 |
| Frase longa / tom calmo | 70-20-10 |
| Gancho / impacto / lançamento | 50-30-20 |
| Premium / minimalista | Monocromático |
| Acento dourado em evidência | Complementar |
| Série de acolhimento, mesmo tom | Análogo |
| Texto em bloco com 3 cores fortes | Tríade — proibido aqui |

## 4. Medidas do formato — Tipo 2 (carrossel)

Medidas tiradas do layout aprovado (`build_tweet_novo.py`, 08/12/2026, slide 1080x1350). Usar estes valores, não valores de memória.

### 4.1 Medidas antigas (layout até 08/12/2026) — referência

- Avatar: centro (146, 138), raio 75, **diâmetro 150 px**. Recorte 150x150 em (71, 63)–(221, 213).
- Cabeçalho: "MAISON de MiMi" sans bold 38 px em x=323, y=100; "@maison.demimi" sans 30 px em x=323, y=150.
- Divisor: linha horizontal y=252, de x=70 a x=1010, largura 2 px.
- Texto: x=72, largura máxima **936 px** (margens de 72 px), alinhado à esquerda. Slide 1: serifada bold 88 px; slides 2–5: serifada 62 px. Altura de linha 1,28× a fonte. Bloco centralizado na metade inferior: y0 = 560 + (690 − altura_do_bloco) // 2, área y 560–1250.

### 4.2 Medidas novas — bolinha 10% maior + área de texto ampliada (o dono, 08/12/2026)

> "Aumente um pouco a bolinha da foto da Fabiana. Uns 10%... E aumentar a área dos textos no carrossels para não ficar muita área vazia."

- **Avatar (bolinha da Fabiana): diâmetro 150 px → 165 px (+10%), raio 75 → 82,5 (usar 82 ou 83 px).** Centro mantido em (146, 138). Recorte novo 165x165 em (64, 56)–(229, 221); colar em (64, 56). Cabeçalho em x=323 mantido (folga de 94 px até a borda direita do avatar).
- **Coluna de texto: 936 px → 960 px de largura** (x=60, margens de 60 px de cada lado).
- **Fonte do texto: slide 1 serifada bold 88 px → 96 px; slides 2–5 serifada 62 px → 70 px.**
- **Altura de linha: 1,28× → 1,32× a fonte.**
- **Área vertical do texto: y 560–1250 → y 500–1250** (o bloco começa 60 px mais acima): y0 = 500 + (750 − altura_do_bloco) // 2.
- Divisor em y=252 mantido. O texto maior + coluna mais larga + bloco mais alto somem com a área vazia — conferir visualmente em 1 slide antes de aprovar o lote.

## 5. Medidas do formato — Tipo 1 (story 720x1280)

Medidas tiradas dos cards aprovados (ver `tweet/SKILL.md`, Tipo 1):

- **Bolinha com a foto do perfume: diâmetro ~298 px em 720 px de largura (~41%), topo a ~7% da altura (y ~90/1280), centro horizontal em 50%, borda dourada fina.** O recorte circular pode cortar a base do frasco ou do rótulo (acontece nos cards aprovados da Lira e do Bad Man Elixir) — aceito, desde que o frasco continue reconhecível e o rótulo legível no essencial. A ordem de +10% do dono (08/12) foi para a bolinha da **Fabiana** (Tipo 2); a bolinha do perfume (Tipo 1) fica nos 298 px medidos.
- "MAISON de MiMi" sans bold logo abaixo da bolinha, centralizado; "@maison.demimi" sans cinza logo abaixo; traço dourado curto centralizado entre o handle e a frase.
- Frase principal serifada grande em negrito, centralizada, 3–4 linhas; subfrase de notas serifada menor, 2 linhas; linha de preço sans cinza ("Nome · 25ml por R$75,00"); rodapé "MAISON de MiMi" sans cinza bem embaixo.
- Fundo fixo da rotação (§2) e técnica de colorir (§3) valem aqui também — Tipo 1 e Tipo 2 contam na mesma sequência de rotação.

## 6. Como criar um post novo

### Novo story tweet (Tipo 1)

1. Pedir ao dono: foto real do produto, frase curta, notas reais, preço e ml conferidos, e o horário de postagem.
2. Escolher o fundo: próximo da rotação (§2) — conferir o fundo do último Tweet em POSTADOS.json/.md; nunca repetir o anterior. Escolher a técnica (§3) — nunca repetir a mesma combinação (cor + técnica).
3. Montar o card 720x1280 no layout da §5, com a foto real no padrão J'adore.
4. Conferir preço/ml contra o CATALOGO.json antes de fechar.
5. Aplicar os metadados da MiMi (Regra nº 3), conferir contra as referências, registrar fundo + técnica em POSTADOS.json/.md e no log do §2, e enviar ao dono para aprovação. Nada é publicado sem ele aprovar.

### Novo tweet emocional (Tipo 2)

1. Pedir ao dono: o tema do dia, as 4 frases em ordem + o slide 5 de fechamento, e a legenda com hashtags. Não escrever as frases por conta própria.
2. Escolher o fundo: próximo da rotação (§2) — conferir o fundo do último Tweet em POSTADOS.json/.md; nunca repetir o anterior. Escolher a técnica (§3).
3. Montar 5 slides 1080x1350 nas medidas da §4.2, uma frase por slide, fechando com "Manda para aquela amiga que precisa ler isso hoje."
4. Conferir ortografia, que as frases são as do dia certo e que nenhuma repete o POSTADOS.
5. Aplicar os metadados da MiMi (Regra nº 3), conferir contra as referências, registrar fundo + técnica em POSTADOS.json/.md e no log do §2, e enviar ao dono para aprovação. Nada é publicado sem ele aprovar.

## 7. Regras que continuam

- **Regras nº 0–4 do QC:** imagem modelo, padrão J'adore, nunca colagem, metadados da MiMi — ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc` antes de criar.
- **Anti-repetição:** frases novas, sem repetir o POSTADOS; conferir POSTADOS.json/.md antes de criar (perfume, tema, frase, cor de fundo e técnica).
- **Regra 6 (BRAND-CONTEXT):** nunca usar nome de marca designer em post de Brand Collection; **nunca pedir "comenta X que eu te mando" — PROIBIDO, sem exceção** (vale "comenta PERFUME", "comenta MUSE" e qualquer variação).
- **Nunca inventar** frasco, notas, ml, preço ou frase. Nunca publicar sem aprovação do dono.

## 8. O que NÃO fazer

- **Tipo 1:** foto de perfume fora do padrão J'adore, frasco distorcido/cortado, colagem (Regras nº 1 e 2); bolinha sem borda dourada ou com foto inventada; frase com erro de ortografia; preço ou ml diferente do verificado; metadado de IA ou metadados da MiMi ausentes (Regra nº 3).
- **Tipo 2:** fundo fora da rotação do §2 ou igual ao do Tweet anterior; mesma técnica do Tweet anterior; texto sem contraste com o fundo (ex.: azul-marinho sobre azul-marinho, cinza claro sobre branco); cabeçalho tweet ausente ou errado; texto centralizado (tem que ser à esquerda); frase com erro de ortografia ou fora da serifada; frase inventada ou trocada de dia; slide 5 "emprestado" de outro dia sem confirmação; preço, produto ou venda direta dentro da arte — esta série não vende no slide; tríade (§3.7); metadado de IA ou metadados da MiMi ausentes (Regra nº 3).
- **Nos dois tipos:** texto escrito dentro da imagem gerada (Regra nº 0 — o texto é composto depois, no builder); foto de perfume no fundo (o fundo é cor sólida fixa); textura ou gradiente no fundo.

## Relacionadas

`tweet` (Tipos 1 e 2) · `sistema-cores-60-30-10` (paletas P01/P04) · `postados` (registro do fundo)

## Enriquecimento operacional (13/12/2026)

### Escolher fundo e técnica sem furar a rotação
1. Ler o log §2 E o POSTADOS: Tipo 1 e Tipo 2 contam na mesma sequência branco→preto→azul-marinho→vermelho-sangue; próximo é o seguinte ao último postado (rascunho não conta como postado — conferir o que foi ao ar). Nunca repetir cor em Tweets consecutivos.
2. Técnica também alterna: nunca repetir a combinação cor+técnica do anterior; escolher pela situação (§3: padrão 60-30-10, calmo 70-20-10, impacto 50-30-20, premium monocromático, série análogo; tríade proibida em texto).
3. Contraste manda: branco→texto #102030; escuros→branco + cinza claro #C9CDD3; dourado #CBAD51 só em bolinha/traço/divisor, nunca bloco de texto.
4. Montar nas medidas §4.2/§5 (avatar 165px, coluna 960px, fontes 96/70px; Tipo 1 bolinha ~298px), fundo sólido sem textura/gradiente/foto desfocada.
5. Registrar fundo+técnica no POSTADOS e no log §2 ao postar/agendar — log desatualizado já gerou cópia errada em outra skill (revisão 13/12); esta é a casa única do registro.

### Conteúdo por tipo
- Tipo 1 vende: frase voz Fabiana + notas reais + preço/ml só em estoque (esgotado sem preço, CTA DM/WhatsApp); foto real na bolinha, frasco reconhecível e rótulo legível no essencial.
- Tipo 2 acolhe: 5 slides, 1 frase emocional por slide, fechamento "Manda para aquela amiga que precisa ler isso hoje.", nenhum preço/produto na arte; frases inéditas conferidas no POSTADOS (comando 32).
- Texto repetido mata o formato (diagnóstico 101: mesmo Tweet 9x em 7 dias) — frase nova ou não posta.

### Erros a evitar
- Fundo fora da rotação ou igual ao anterior; texto centralizado no Tipo 2 (é à esquerda); cabeçalho errado; slide 5 emprestado de outro dia sem confirmação.
- Foto de perfume no fundo, gradiente/textura, texto dentro de imagem gerada, metadado de IA.

### Aceite
Cor+técnica inéditas na sequência, medidas conferidas em 1 slide antes do lote, QC/metadados, registro no log e POSTADOS.

## Comparação tweets — modelo mesclado (26/12/2026)

Denominador comum com a Muse da Fabiana (ver `qc` § QC MiMi único),
sem duplicar o layout acima:

- **Story tweet:** modelo card com produto (foto real), notas, ml,
 fixação e CTA — **sem preço** na arte.
- **Carrossel tweet:** mescla — bolinha e frase grande nossas + nome
 Fabiana no cabeçalho; **cores alternadas por slide** (não só entre
 posts), com numeração de slide e rodapé no modelo deles.

### QC pequeno do tweet (26/12/2026)

Ver `qc` § QC pequeno. No tweet, zoom 100% obrigatório na bolinha da
Fabiana e na bolinha do produto antes de agendar: foto correta nossa
em alta resolução, rosto preenchendo o círculo com anel dourado,
sem faixa no topo, sem artefato, sem foto mole e **sem proporção
achatada/distorcida** — escala proporcional + crop, nunca esticar
eixo. Produto retangular colado ou pequeno reprova; entra maior e
nítido na bolinha do card.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
