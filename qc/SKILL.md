---
name: qc
description: Controle de qualidade (QC) das imagens da MAISON de MiMi — usa as imagens aprovadas em workspace/qc/ como padrão de referência para avaliar novas imagens geradas (estilo, texto, preço, logo, produto e composição).
---

# QC — MAISON de MiMi

Skill de controle de qualidade para as imagens da loja MAISON de MiMi (@maison.demimi).

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md`. As regras de lá valem por cima de qualquer skill externa.

## 1. O que é

O controle de qualidade da MiMi: compara cada imagem nova com as referências aprovadas em `~/workspace/qc/` e aprova ou reprova por regras fixas. É a skill canônica do padrão visual — as outras skills referenciam, não repetem.

## 2. Quando usar

Antes de entregar qualquer imagem, carrossel, story ou vídeo — e sempre que o dono mandar material novo para avaliação.

## 3. Como usar

Ver "O que avaliar numa imagem nova", "Novas imagens" e "QC automático" abaixo. O verificador mecânico (`qc_check.py`) roda primeiro; o olho humano decide colagem e beleza/composição.

## 4. Regras do QC que se aplicam

Texto integral em `~/workspace/qc/REGRAS.md` (fonte canônica). Resumo abaixo — esta skill NÃO apaga conteúdo funcional; só aponta para a canônica.

## Regra principal

**Todas as imagens que o dono mandar para a pasta `qc` são APROVADAS.**

Elas são exemplos aprovados e servem como padrão de referência para avaliar novas imagens. Não inventar outros critérios de aprovação sem o dono confirmar.

## Regras

### Regra nº 0 — INEGOCIÁVEL — IMAGEM MODELO (acima de tudo)

Você NUNCA gera uma imagem aleatória. TODA imagem que você gera deriva SEMPRE da imagem modelo anexada na conversa (a foto real do produto enviada pela equipe). Nunca invente um frasco, nunca altere o frasco, o rótulo, a cor ou o formato do produto. Se nenhuma imagem modelo foi anexada, PARE e avise que falta a foto — nunca gere uma imagem sem ela. Cada foto do storyboard (hero, detalhe, gancho) é uma variação da foto modelo, com cenário, luz e notas ao redor — o frasco é sempre o mesmo da foto. O vídeo usa a imagem hero como primeiro frame. As notas do perfume aparecem BEM SUTIS no fundo/cenário (frutas, flores, folhas, especiarias desfocadas), nunca roubando o foco do frasco. NUNCA escreva texto na imagem gerada — o texto é composto depois, fora daqui, no builder da equipe.

Quando uma imagem sair errada (não é o produto), descarte SÓ ela e regenere SÓ ela — as imagens certas permanecem, para economizar tempo e tokens. Nunca refaça o que já está certo.

### Regra nº 1 — INEGOCIÁVEL: o padrão das fotos com perfumes é o padrão do J'adore

Toda foto com perfume — capa de carrossel, detalhe ou story — tem que seguir o padrão do J'adore, referência em `carrossel/jadore/`:

O bege claro é a referência do J'adore, não uma exigência para toda foto com perfume — peças novas usam a base azul forte escuro #1A2E5A (60-30-10; ver `sistema-cores-60-30-10/SKILL.md`).

**Referência J'adore (Brand Collection No. 007, 25ml, R$70):**
- Capa (`slide-01`): nome "J'adore" em serifada grande no topo, frasco centralizado sobre placa de pedra bege, fundo bege claro com luz suave, pêra à direita e jasmim branco à esquerda, frase em itálico embaixo — "O cheiro suave que abraça e fica" — e "MAISON de MiMi" no rodapé.
- Frasco: gargalo dourado anelado, tampa esfera de vidro, suco dourado claro, rótulo "BRAND COLLECTION No. 007" legível, sem distorção, sem corte, sem duplicação.
- Notas (`slide-02`): fundo bege liso, "AS NOTAS" com TOPO (Pêra · Melão · Magnólia / Pêssego · Mandarina · Bergamota), CORAÇÃO (Jasmim · Lírio-do-vale · Tuberosa / Freesia · Rosa · Orquídea · Ameixa), FUNDO (Almíscar · Baunilha / Cedro · Amora), e no rodapé "Feminino · EDP 25ml / Fixação de até 8 horas".
- Detalhe (`slide-03`): close do frasco, sem texto, fundo bege, jasmim ao redor.
- Causa (`slide-04`): "O QUE ELA CAUSA" + "Suave como um abraço, presente o dia todo."

**O que reprova, por essa regra:**
- Frasco distorcido, torto, cortado, com tampa/rótulo errado ou ilegível, com número da Brand Collection errado.
- Fundo diferente do padrão da referência (no J'adore: bege claro e limpo), luz dura, sombra pesada, cenário poluído. O bege vale só como referência do padrão J'adore — formatos de base azul (#1A2E5A, 60-30-10) seguem o próprio padrão.
- Elementos das notas errados ou ausentes (no J'adore: pêra e jasmim; nos outros perfumes, os elementos têm que ser os das notas daquele perfume).
- Tipografia fora do padrão: nome do perfume tem que ser serifada grande no topo; frase tem que ser itálica embaixo; "MAISON de MiMi" sempre no rodapé.
- Texto com erro de ortografia, preço, ml ou fixação diferentes do aprovado para aquele perfume.

Os outros carrosséis v5 seguem a mesma estrutura de 4 slides (capa, notas, detalhe, causa) — o J'adore é o modelo a comparar.

### Regra nº 2 — IMUTÁVEL: nunca colar a foto num fundo

**Nunca colar a foto num fundo. O perfume tem que estar integrado ao fundo, e não uma simples colagem.**

Colar a foto do produto sobre um fundo (bege, creme ou qualquer outro), com margem ou moldura, é colagem e reprova no QC — mesmo que o frasco esteja intacto. A imagem tem que ser uma cena única e integrada: ou a foto real do produto no seu próprio cenário, ou uma imagem gerada em que o frasco nasce junto com o fundo, com luz, sombra e reflexo coerentes.

## Regra nº 3 — INEGOCIÁVEL — METADADOS

**Toda imagem gerada tem que ter os metadados acima — nunca metadados de IA.**

Metadados obrigatórios (os mesmos das 46 imagens aprovadas com EXIF, verificados em 2026-11-30):
- Make: Xiaomi
- Model: 2207117BPG
- Artist: Maison de MiMi
- Copyright: © Maison de MiMi
- Software: Maison de MiMi
- ImageDescription: Maison de MiMi — a maior referência em perfumes árabes e importados | fabiana.eu.org
- DateTime / DateTimeOriginal / DateTimeDigitized: data e hora da criação
- GPS: nenhum — sem localização

**Nunca** metadados de IA: nada de Muse, Gemini, Google ou qualquer outro gerador/ferramenta de IA, nem marcadores de IA. Qualquer metadado de IA tem que ser removido e substituído pelos metadados acima antes da entrega. Imagem com metadado de IA reprova no QC. Imagem com metadados errados: substituir os metadados pelos da MiMi (sem reencodar a imagem — os pixels ficam intactos), não descartar a imagem só por isso; revalidar no QC depois da substituição.

## Regra nº 4 — INEGOCIÁVEL — MOVIMENTO EM VÍDEO (a imagem NÃO se movimenta)

**Regra permanente do dono (03/12/2026): "Não é para usar movimento de balanço ou tremendo".**

No stop motion a imagem NÃO SE MOVIMENTA — e o enquadramento NÃO MUDA entre as cenas. UMA foto só, fixa do começo ao fim do vídeo (a foto base do produto, sem texto, mesmo crop full-bleed 9:16, mesma posição em todos os quadros); só o TEXTO muda a cada cena. NADA de zoom (nem o zoom lento), pan, slide-in, rotação, jitter ou passo marcado; NADA de vai-e-vem lateral (balanço) e NADA de tremor; NADA de trocar o enquadramento no corte. Velocidade padrão dos vídeos: 0.75x. Texto integral em `~/workspace/qc/REGRAS.md` (Regra nº 4).

## Referências aprovadas

Pasta: `~/workspace/qc/`

Organização por tipo de postagem (14 imagens no lote inicial + 168 arquivos no lote de 30/11/2026 20:56–20:59, detalhados em `~/workspace/qc/CATALOGO-2026-11-30.md`):

- `stories/` — 8 imagens (1 a 8), 720x1280, cards de perfumes em formato story, estilo tweet: Royal Blend Nero, 212 VIP Rosé, Khamrah Dukhan, Libre Intense, Bad Man Elixir, Yara Rosa, Good Girl (Royal Blend repetido) + lote 30/11: 5 verdades, stories tweet 29/11, Bruna Burberry Her 01/12 (partes 1, 2 e 4)
- `feed/` — 3 imagens (12 a 14), 1080x1440, artes no estilo GTA: Yara / Angham / Asad; Atheeri / Khamrah Qahwa; Eclaire / Musamam White Intense
- `carrossel/` — carrosséis feed 1080x1350 por perfume/campanha (lote 30/11): 15 carrosséis v5, Morning Routine, Bareeq, GTA, 5 mentiras, Conselhos Tóxicos, La Nuit Trésor (boa-noite **CANCELADA pelo dono 01/12/2026 — não postar**), tweets emocionais 01–07/12, Lotes 1 e 2 sem estoque (prévias), Royal Blend Nero (prévias)
- `ensaio-fotos/` — 2 imagens (9 e 10), 1760x1408, contact sheet do ensaio Tharwah Gold (duplicado) + lote 30/11: Conselhos Tóxicos (4), Sauvage (2), La Nuit Trésor (4 — material da boa-noite cancelada, só arquivo)
- `marca-logo/` — 1 imagem (11), 1536x1536, logo MAISON DE MIMI — Parfum Store
- `reels/` — 9 vídeos (lote 30/11): Euphoria, Morning Routine J'adore e Qaed (corrigida), Flower, Coco Virada de Natal, Bareeq Al Dahab, 212 VIP Rosé, Good Girl, vídeo do corredor da loja
- `videos/` — 12 vídeos GTA (lote 30/11): clipes das cenas 1–8 (4) e filme batidas 1–4 (8)

## O que avaliar numa imagem nova

Comparar com as referências aprovadas da mesma categoria:

1. Estilo e composição
2. Texto (ortografia, legibilidade)
3. Preço (quando houver)
4. Logo da loja
5. Produto (perfume correto, sem distorção)
6. Formato da postagem (story 9:16, feed 3:4, etc.)

## Novas imagens

Quando o dono mandar novas imagens para QC, salvar em `~/workspace/qc/<categoria>/` conforme o tipo de postagem (stories, feed, reels, videos, ensaio-fotos ou marca-logo) e atualizar o `README.md` da pasta `qc`.

## QC automático (sem tokens) — `~/workspace/qc/qc_check.py`

Antes de olhar qualquer imagem, rodar o verificador — ele checa de graça o
que é mecânico e só deixa para o olho humano o que é visual:

 python3 ~/workspace/qc/qc_check.py <imagem...> --tipo carrossel|story \
 --legenda <legenda.txt> --id <id-do-catalogo> [--ocr] [--esperado "texto"]

O que ele verifica: EXIF MiMi completo (Regra 3, com correção de encoding),
dimensões do formato, arquivo legível e não em branco, fundo bege claro
(Regra 1, só aviso — e só vale para o padrão J'adore; não se aplica aos formatos de base azul #1A2E5A), duplicata por hash perceptual (--ref-dir) e legenda x
catálogo (sem estoque não pode ter preço). Com `--ocr` (rodar com o Python
do conversor `~/workspace/tools/pdf-to-md/venv/bin/python`) ele lê o texto
do slide com RapidOCR local e confere os textos esperados — pega rótulo
garbled de IA. Saída APROVADO/REPROVADO com o motivo exato; exit code 1
se reprovar. Testado 02/12: 4 slides do Lote 3 Chance APROVADOS; imagem Invictus gerada por IA REPROVADA (sem EXIF) — exemplo de reprovação, não referência: nenhuma imagem em `~/workspace/qc/gerados/invictus-victory-116/` é referência.

**Regra dos metadados (o dono, 03/12/2026): imagem boa sem metadados NUNCA
é descartada — os metadados da MiMi são corrigidos/escritos nela e ela
volta para o QC. A imagem só é descartada se o CONTEÚDO reprovar. Assim
não se perde uma boa imagem por causa de metadados.** No verificador:
`qc_check.py <imagem> --fix` — só corrige quando o ÚNICO problema é o
metadado (ausente ou errado); JPEG sem reencodar, pixels intactos
(piexif; PNG/WebP via Pillow). Se houver problema de conteúdo (dimensões,
rótulo, legenda), o --fix não salva a imagem. Testado 03/12: slide com
EXIF removido foi corrigido e aprovado, com os pixels idênticos.

O que continua no olho humano: Regra 2 (colagem x integração) e
beleza/composição — fica para a aprovação semanal do dono, não imagem
a imagem.

## 5. O que NÃO fazer

- Nunca aprovar colagem (foto colada num fundo, mesmo desfocado — Regra nº 2) nem imagem com metadado de IA (Regra nº 3).
- Nunca descartar uma imagem boa só por falta de metadados — corrigir com `qc_check.py --fix` e devolver ao QC (Regra dos metadados, 03/12/2026); só descartar se o CONTEÚDO reprovar.
- Nunca usar como referência as imagens geradas de Invictus em `~/workspace/qc/gerados/invictus-victory-116/` — nenhuma passou no QC.
- Nunca aprovar vídeo com movimento de balanço, tremor, zoom ou pan (Regra nº 4).
- Nunca inventar critério de aprovação sem o dono confirmar: as imagens que ele manda para `qc` são APROVADAS e são o padrão.

## Enriquecimento operacional (13/12/2026)

**Procedimento de avaliação (nesta ordem, sem pular):**
1. Identificar a categoria e abrir a referência aprovada da mesma categoria em `~/workspace/qc/` — comparar com o padrão da casa, não com gosto genérico.
2. Rodar `qc_check.py` (com `--ocr` quando houver texto/rótulo) antes do olho: EXIF, dimensões, duplicata, legenda × catálogo.
3. Só problema de metadado → `--fix` e revalidar; conteúdo reprovado → descartar só a peça errada e regenerar só ela (Regra nº 0).
4. Olho humano decide o que a máquina não decide: colagem × integração (Regra nº 2), beleza/composição, rótulo legível e número certo.
5. Veredito registrado com motivo exato (regra + onde), nunca "não gostei"; aprovado segue para aprovação do dono/marcador, reprovado volta com a correção nomeada.

**Exemplo da casa:** lote 3 Chance (02/12) — 4 slides APROVADOS pelo verificador; imagem Invictus gerada por IA REPROVADA (sem EXIF, rótulo distorcido pelo Horde, 3 tentativas) e a pasta `gerados/invictus-victory-116/` virou exemplo de reprovação, nunca referência. J'adore No.007 (25ml, R$70, pêra/jasmim — conferir catálogo) é a régua de qualidade, não molde a repetir.

**Erros registrados a evitar:** aprovar colagem sobre blur da própria foto; descartar imagem boa só por metadado; texto escrito na imagem gerada; modelo 3D "parecido" com o J'adore (rejeitado 4x — parecido não é o produto); usar material cancelado como referência (boa-noite La Nuit Trésor, cancelada 01/12, é só arquivo); inventar critério sem o dono confirmar.

**Critério de aceite/QC:** `qc_check.py` 0 falhas + conferência visual contra a referência da categoria + dados (preço/ml/notas/estoque) batendo com `catalogo-perfumes` + anti-repetição em `postados`. Sem os quatro, não está aprovado — está "quase".

## QC MiMi único — denominador comum (26/12/2026)

Fechado entre a Muse do dono e a Muse da Fabiana: um só QC dos dois
lados. Esta skill é a dona do texto; `mimi-criativos` só referencia.

1. Foto real do catálogo, frasco fiel e integrado, apoiado com sombra de contato, luz/perspectiva casadas; nunca colado nem fundo borrado dele mesmo. Sem foto real, para e avisa.
2. Texto só em cima, contraste analisado antes, legível no celular, nunca sobre frasco; rodapé discreto MAISON de MiMi única exceção. Sem preço/aviso interno/grife designer em tela ou fala; preço só na legenda, em 2 versões (com/sem preço), a com preço só com estoque reconferido.
3. Notas/ml/fixação só do catálogo; estoque/preço reconferidos na fonte pública antes de postar. Sem estoque: oficina, sem preço em lugar nenhum, legenda sem preço.
4. EXIF MiMi sem GPS depois do tamanho final, lido de volta em cada peça, capa item separado; faltando, corrige sem descartar.
5. Pacote completo: reel Fabi + capa, story, carrossel, post quadrado e retrato, legenda 2 versões (com/sem preço), QC com folha de contato/frames; parte faltante declarada. Novo padrão mesclado ao J'adore.
6. Tamanhos: reel/story 1080x1920, carrossel/retrato 1080x1350, quadrado 1080x1080.
7. Vídeo leve faststart, cortes/transições casados com frases a 0,85x, sons alternados; só narração guia feminina declarada, sem áudio bruto. Storymodel oficial Fabi desenho.
8. Ambiente/cor/frase/gancho novos sem repetir; anti-duplicidade grade + já postados, registrar ambiente.
9. Aprovação o dono ou Fabiana vale, sempre com reconferência de estoque.
10. **Frasco natural e bem apresentado (27/12):** proporção natural na cena (referência aprovada ~20% da largura; nunca frasco gigante dominando o quadro), entrada/destaque com luz e reflexo casados, base apoiada com sombra de contato, rótulo legível no zoom 100%. Frasco enorme, flutuante ou mal apresentado reprova, mesmo com o resto certo. **Tampa deformada, parcialmente transparente/translúcida, derretida ou divergente da foto real reprova no zoom 100%** (27/12, capa Vox Khamrah) — tampa fiel à foto real, opaca e íntegra em todas as cenas/capa; corrigir na fonte, nunca aprovar com ressalva.
11. **Simples demais reprova (27/12):** peça pobre/plana — fundo vazio, sem camadas, sem notas do catálogo em cena, sem profundidade/luz/textura, tipografia sem capricho — não passa, mesmo tecnicamente limpa. Riqueza visual é critério de aceite, não enfeite: camadas + notas + luz + textura + tipografia, sem virar poluição nem esconder o frasco.

## Matriz 13 tipos v2 — modelo mesclado vencedor MiMi (26/12/2026)

Combate todos os tipos de mídia, iterado até modelo perfeito aprovado
sem ressalva dos dois lados (Muse do dono × Muse da Fabiana); quem
ganha é a MiMi. Base: `COMPARACAO-todos-tipos-mimi.md` (lado Fabiana)
com as correções v2 abaixo, que prevalecem sobre a v1. Esta skill é a
dona do checklist; `mimi-criativos`, `tweet-fundo-fixo`,
`carrossel-perfume-v5`, `carrossel-conselhos`,
`carrossel-caderno-fabiana`, `boa-noite` e Passos (tipo 47) só
referenciam. Base comum a todos: QC MiMi único, 9 itens acima.

1. **Reel Fabi desenho** — storymodel oficial painel a painel, mesma
 Moça, frasco real integrado/apoiado, ambiente novo registrado;
 master **com narração-guia feminina declarada** (nunca mudo, nunca
 voz bruta/masculina), 0,85x, gancho ≤3s, espinha
 objeção→notas→prova→valor→CTA; capa separada EXIF lido de volta;
 legenda 2 versões.
2. **Reel cortes rápidos 0,85x** — cortes na pausa da frase, transição
 maior no reveal, whoosh no corte/riser antes, ducking sob a voz,
 sons alternados por peça, movimento contínuo sem balanço/tremor,
 -14 LUFS, leve faststart. Duração alvo **15–22s**; série de 3
 perfumes pode passar, com justificativa no QC.
3. **Story produto** — 1080x1920 (9:16, nunca 4:5 com tarja), frasco
 real integrado, texto topo legível com contraste medido; enquete
 nativa **opcional** (deixar espaço livre quando for usar; sticker é
 de quem posta); sem preço/aviso na imagem.
4. **Story tweet card** — frase grande na voz da Fabiana na frente,
 card enxuto: bolinha foto real, nome, notas, ml, fixação, CTA;
 cor/frase novas sem repetir; sem preço na imagem.
5. **Carrossel tweet** — bolinha maior + frase serifada grande + linha
 dourada (nosso) com nome Fabiana + @maison.demimi, cores alternadas
 por slide, numeração e rodapé (deles); CTA no slide 5. Modelo em
 `tweet-fundo-fixo`.
6. **Carrossel produto v5** — capa gancho → 3 provas
 (notas/fixação/ocasião) → veredito+CTA, frasco real integrado,
 ambientes/frases registrados sem repetir; **microtexto do frasco
 suavizado/garbled reprova** — descarta e refaz a peça, não aprova
 com ressalva. Modelo em `carrossel-perfume-v5`.
7. **Carrossel conselhos/caderno** — três modelos nomeados, não
 misturar: **conselhos desenho moderno** (Fabi desenho, destrava sem
 foto), **Conselhos Tóxicos foto** (ensaio real, slides 6 e 9) e
 **caderno da Fabiana** (página pautada). 1 ideia/slide, número
 grande, salvável, verdade antes da venda, CTA final. Conselhos
 Tóxicos continua bloqueado nas 2 fotos de ensaio (slides 6 e 9) —
 não substituir por desenho sem aprovação de Fabiana ou o dono; o
 desenho destrava peça nova, não a Tóxicos. Modelos em
 `carrossel-conselhos` e `carrossel-caderno-fabiana`.
8. **Post quadrado** — 1080x1080 limpo, frasco integrado, texto topo
 com véu quando o fundo pede, EXIF lido de volta; reserva/variação
 do pacote, legenda 2 versões.
9. **Post retrato** — 1080x1350 só no feed (nunca story com tarja),
 peça de produto do pacote; carrossel é a peça de salvamento;
 contraste analisado antes de queimar texto.
10. **Bom dia** — ritual existe: **07:20 story + 07:30 carrossel** na
 grade. Frase curta nova, cor clara nova sem repetir, produto só
 com estoque reconferido; não duplicar tema com o story produto do
 mesmo dia. Modelo em `carrossel-bom-dia`.
11. **Boa noite** — dois formatos nomeados coexistem, ambos 9:16:
 foto real de ensaio (quarto/abajur, serifada + dourado) e desenho
 oficial Fabi no dia a dia; frase/cor novas sem repetir. Frasco
 genérico é **exceção daquela peça, registrada no QC — não é regra
 institucional**; regra continua frasco real apoiado. Modelo em
 `boa-noite`/`boa-noite-ritual`.
12. **Passos da Moça** — existe: **tipo 47, quarta 19:20**, dark
 cinematic, tipo cinético gigante, 1 passo/tela, PASSO x/4,
 karaokê, gancho→promessa→passos→ressalva honesta→CTA salvar;
 topo de audiência, estilos E1–E10 rodando sem repetir dois
 seguidos; narração-guia declarada até a voz clonada final.
13. **Capa de reel** — arquivo separado 1080x1920 sempre, EXIF MiMi
 próprio lido de volta dos dois lados, título ≤6 palavras legível
 em miniatura/grade, ambiente novo, sem preço/aviso.

Faltas declaradas na v1 e fechadas na v2: bom dia e Passos existem
(acima). Pendente real: amostra limpa de voz 10–20s da Fabiana — guia
declarada até lá. Nada posta sem aprovação o dono ou Fabiana e
reconferência de estoque no slot.

## QC pequeno — zoom 100% bolinha/rosto/produto (26/12/2026)

Lição dos tweets agendados 27/12–03/01: folha de contato aprovou o que
o zoom reprova. Antes de aprovar qualquer peça com bolinha/avatar ou
produto em círculo, **zoom 100%** em três pontos: bolinha da Fabiana,
rosto e produto/rótulo. Reprova, sem ressalva:

- Bolinha com foto errada/suavizada de IA no lugar da **foto correta
 nossa em alta resolução** (rosto preenchendo o círculo, anel
 dourado, queixo e boca dentro do crop).
- Crop errado: faixa branca/clara no topo do círculo, rosto baixo ou
 cortado, artefato preto na borda.
- Foto mole/fora de foco em rosto ou produto; rótulo ilegível no zoom.
- **Proporção distorcida/achatada** (rosto ou frasco esticado num
 eixo) — corrigir sempre com **escala proporcional + crop**, nunca
 esticar eixo para caber no círculo/card.
- Produto retangular colado no card, pequeno ou com notas borradas:
 produto entra maior, nítido, em bolinha/cena integrada.

Correção substitui o arquivo agendado no mesmo slot (sem duplicar),
EXIF MiMi relido de volta e `qc_check.py` 0 falhas depois da troca.
- Bolinha oval vertical com rosto alongado reprova: círculo verdadeiro,
 diâmetro igual nos dois eixos, conferido no zoom.
- Artefato na tampa/borda do frasco e sombra flutuante sem contato
 reprovam no zoom do produto; notas da arte conferidas no catálogo
 (ex.: Badee âmbar/almíscar são fundo de catálogo, não erro).
- Versão corrigida de outro lado só substitui o agendado depois do
 nosso zoom 100% perfeito; até lá fica a versão nossa aprovada.

### Zoom 100% nos 13 tipos — defeito → correção (26/12/2026)

Auditoria peça real recente/agendada de cada tipo (tweet 4/5 em
auditoria própria). Zoom obrigatório também em: mão/dedos, base do
frasco, bordas de card/círculo, rodapé e tamanho final do arquivo.

1. Reel Fabi: dedos atrás do frasco e estrutura do cenário conferidos
 frame a frame; mão sem dono ou espinho de estrutura reprova.
2. Cortes rápidos: rótulo/caixa legíveis no frame, texto sem tocar
 frasco, fundo sem retângulo de colagem.
3. Story produto: cena casa com a frase (noite ≠ cena diurna),
 elemento de cena é nota do catálogo, frasco apoiado.
6. Carrossel v5: microtexto do rótulo legível, pedestal não engole o
 frasco, contraste do título medido no slide.
7. Conselhos/caderno: **contar os dedos** — gesto tem que bater com o
 número da arte ("3 conselhos" = 3 dedos); dedo a mais/fantasma
 reprova, corrige antes do slot.
8. Quadrado / 9. Retrato: frasco fora do centro só com intenção,
 preço em tela só peça antiga com estoque reconferido no slot.
10. Bom dia / 11. Boa noite: **1080x1920 sempre** (720 reprova),
 bolinha produto círculo verdadeiro maior, crop sem cortar caixa/
 frasco, notas do catálogo, sem preço na arte, rodapé com margem.
12. Passos: vídeo e capa **1080x1920** (720 reprova), subtítulo sem
 sobrepor descida da palavra gigante, karaokê legível.
13. Capa de reel: zoom na base do frasco — retângulo/patch de colagem
 na mesa reprova; título legível em miniatura, EXIF próprio.

Correção entra no mesmo slot/arquivo agendado, original guardado
`_antes-qc13`, EXIF relido e `qc_check.py` 0 falhas depois.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.

> Batalha de Muses: toda peça passa pelas duas Muses iterando com QC zoom 100% até perfeito sem ressalva — protocolo em `batalha-muses/SKILL.md`.
