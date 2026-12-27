---
name: tweet
description: Tweet da MAISON de MiMi — skill unificada dos dois tipos estilo Tweet: Tipo 1 "Stories Tweet com bolinha" (stories 720x1280, foto do perfume na bolinha dourada, frase + notas + preço) e Tipo 2 "Tweet simples / emocional" (carrossel, uma frase por slide). Fundos fortes em rotação (branco, preto, azul-marinho, vermelho-sangue) desde 08/12/2026.
---

# Tweet — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Skill unificada do Tweet. Consolida as skills `stories-tweet` (Tipo 1) e `tweet-emocional` (Tipo 2), que agora são ponteiros curtos para esta skill (conteúdo consolidado aqui em 02/12/2026, P3 — nada foi perdido: os 13 cards do Tipo 1 e os 29 slides do Tipo 2 estão transcritos abaixo, com as correções da verificação visual de 30/11/2026).
>
> **Layout e cor — casa única:** o COMO MONTAR (fundo fixo, medidas, bolinha 10% maior, área de texto ampliada, técnicas de colorir) vive em `tweet-fundo-fixo/SKILL.md` (criada 08/12/2026, ordem do dono). Esta skill guarda o arquivo de conteúdo; para construir um post novo, ler a `tweet-fundo-fixo`.
>
> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo dono para `~/workspace/qc/` são APROVADAS e são o padrão de referência.

## 1. O que é

Skill unificada do Tweet: dois tipos com o mesmo sistema visual (tipografia serifada, cabeçalho "MAISON de MiMi @maison.demimi") e **fundo forte em rotação — branco, preto, azul-marinho e vermelho-sangue (§3.1, ordem do dono 08/12/2026)**. O que muda é a função:

### Os dois tipos — visão geral


Os dois tipos partilham o mesmo sistema visual: **tipografia serifada, cabeçalho "MAISON de MiMi @maison.demimi" e fundo forte em rotação (§3.1)**. O que muda é a função:

| | Tipo 1 — Stories Tweet com bolinha | Tipo 2 — Tweet simples / emocional |
|---|---|---|
| Função | **Vende** o perfume: foto, frase, notas e preço | **Acolhe**: uma frase emocional por slide, sem produto e sem preço |
| Formato | Stories 720x1280 (9:16), JPEG | Carrossel feed 1080x1350 (4:5), JPEG |
| Foto | Sim — recorte da foto real do perfume dentro da bolinha dourada | Não — só o avatar da dona no cabeçalho |
| Texto | Frase principal + subfrase de notas + linha de preço | Uma frase emocional por slide; último slide é o fechamento |
| Preço/ml | Sempre visíveis no card | Nunca na arte |
| Skill antiga (subtipo) | `stories-tweet` | `tweet-emocional` |

## 2. Quando usar

Tipo 1 quando o card vende um perfume (foto, frase, notas, preço — só com estoque e preço verificado). Tipo 2 quando o post acolhe (frase emocional, sem produto e sem preço).

## 3. Como usar

### Cores medidas (amostragem de pixels com PIL, 2026-11-30)


Valores medidos nas imagens aprovadas — usar estes, não valores de memória:

- **Fundo: #FFFFFF** (branco puro, confirmado em todos os cards dos dois tipos).
- **Dourado da bolinha e do traço: mediana #CBAD51; faixa dominante #C0A050–#D0B060** (pico do histograma #D0B050). Referência aproximada antiga ~#C9A227 — o valor medido é #CBAD51.
- **Texto principal azul-marinho bem escuro: núcleo #102030; mediana #212937** (Tipo 1: mediana (33, 41, 55); Tipo 2: mediana (32, 41, 55)).
- **"MAISON de MiMi" (sans bold): mesmo azul-marinho do texto principal.**
- **"@maison.demimi": cinza claro, ~#B6B7BB** (amostragem fina — texto pequeno, varia com o antialiasing/JPEG).
- **Linha de preço (Tipo 1): sans cinza escuro, ~#4D535D.**
- **Rodapé "MAISON de MiMi" (Tipo 1): cinza, mediana #818489.**
- **Linha horizontal do cabeçalho (Tipo 2): cinza bem claro, #E8E8EA** (era do fundo branco — ver §3.1 para fundos escuros).

### 3.1 Fundos fortes em rotação (o dono, 08/12/2026)

A rotação de fundos (branco → preto → azul-marinho → vermelho-sangue), os tons exatos, o contraste por fundo e o **registro de fundos usados** vivem numa fonte só: `tweet-fundo-fixo/SKILL.md` §2 — ler lá antes de criar um Tweet novo e registrar o fundo lá e em POSTADOS. (Cópia removida na revisão de 13/12/2026: o registro duplicado aqui estava desatualizado em relação ao log completo de `tweet-fundo-fixo`.)

### TIPO 1 — Stories Tweet com bolinha


### Formato

- **Stories 720x1280 (9:16), JPEG.** Um card por perfume, uma frase por card.

### Layout (de cima para baixo, tudo centralizado)

**Fundo: forte em rotação (§3.1). Cores do texto seguem o contraste do §3.1 (azul-marinho #102030 sobre branco; branco #FFFFFF sobre fundos escuros).**

1. **Bolinha com a foto do perfume** — círculo com recorte da foto real do produto (frasco/rótulo, nunca foto inventada), borda dourada fina. Medido no card Flower: diâmetro ~298 px em 720 px de largura (~41% da largura), topo a ~7% da altura (y ~90/1280), centro horizontal em 50%. O recorte circular pode cortar a base do frasco ou do rótulo (acontece nos cards aprovados da Lira e do Bad Man Elixir) — aceito, desde que o frasco continue reconhecível e o rótulo legível no essencial.
2. **"MAISON de MiMi"** — sans bold, azul-marinho escuro, centralizado, logo abaixo da bolinha.
3. **"@maison.demimi"** — sans regular, cinza claro, centralizado, logo abaixo do nome.
4. **Traço dourado curto** — linha horizontal fina, dourada, centralizada, entre o handle e a frase principal.
5. **Frase principal** — serifada grande, em negrito, azul-marinho bem escuro, centralizada, 3–4 linhas. Vende a sensação, não o frasco ("O cheiro do primeiro encontro.", "Ele passa e o cheiro fica.").
6. **Subfrase de notas** — serifada menor, mesmo azul, centralizada, 2 linhas. Lista as notas reais do perfume ("Rosa da Bulgária, violeta de Parma e baunilha."). Exceção: o card avulso do Nero "Tem cheiro que chega antes de você." não tem subfrase de notas.
7. **Linha de preço** — sans cinza escuro, centralizada: "Nome · 25ml por R$75,00" (ou "100ml por R$380,00" no Nero). Exceção: o card avulso do Nero não traz a linha de preço na arte — o preço (R$380, 100ml) vem do encaminhamento, não do card.
8. **Rodapé "MAISON de MiMi"** — sans cinza claro, centralizado, bem embaixo do card.

### Conteúdo real aprovado — 13 cards

#### Lote inicial — `~/workspace/qc/stories/` (8 imagens, 720x1280)

| Arquivo | Perfume | Frase principal | Notas (subfrase) | Preço |
|---|---|---|---|---|
| `1000473231_1_fdel.jpg` | Royal Blend Nero | "Elegante, misterioso e sedutor." | "Noz-moscada, maçã e canela." | 100ml por R$380,00 |
| `1000473230_2_33k9.jpg` | 212 VIP Rosé | "A festa começa com ele." | "Champanhe rosé, flor de pêssego e almíscar branco." | 25ml por R$75,00 |
| `1000473229_3_otez.jpg` | Khamrah Dukhan | "O árabe que aquece a noite." | "Canela, tâmaras e baunilha." | 100ml por R$375,00 |
| `1000473228_4_rt2u.jpg` | Libre Intense | "Liberdade com assinatura." | "Lavanda, flor de laranjeira e baunilha." | 25ml por R$75,00 |
| `1000473227_5_bhof.jpg` | Royal Blend Nero (repetido — arquivo idêntico ao `1000473231_1_fdel.jpg`, mesmo SHA256) | "Elegante, misterioso e sedutor." | "Noz-moscada, maçã e canela." | 100ml por R$380,00 |
| `1000472886_6_npqg.jpg` | Bad Man Elixir | "Ele entra, e o ar muda." | "Sálvia, lavanda e couro." | 25ml por R$80,00 |
| `1000472884_7_d1kx.jpg` | Yara Rosa | "O doce que abraça antes do oi." | "Frutas tropicais, orquídea e baunilha." | 25ml por R$85,00 |
| `1000472885_8_2lya.jpg` | Good Girl | "O salto que entra antes de você." | "Amêndoa, café e tuberosa." | 25ml por R$85,00 |

#### Stories tweet 29/11 — `~/workspace/qc/stories/stories-tweet-29-11/` (4 imagens, 720x1280)

| Horário | Arquivo | Perfume | Frase principal | Notas (subfrase) | Preço |
|---|---|---|---|---|---|
| 14:00 | `flower-1400-ea4bc23e.jpg` | Flower by Kenzo | "O cheiro do primeiro encontro." | "Rosa da Bulgária, violeta de Parma e baunilha." | 25ml por R$75,00 |
| 15:30 | `lira-1530-6d91c7f0.jpg` | Lira | "Perguntaram o que ela estava usando." | "Bergamota, romã, baunilha e caramelo." | 25ml por R$85,00 |
| 17:00 | `sauvage-1700-79aaf7a6.jpg` | Sauvage | "Ele passa e o cheiro fica." | "Pimenta e lavanda — o fresco que dura o dia inteiro." | 25ml por R$70,00 |
| 18:30 | `jadore-1830-2b6a0328.jpg` | J'adore | "Jasmim, rosa e baunilha — o cheiro que fica." | "Pêra e melão na saída, jasmim no coração." | 25ml por R$70,00 |
| 20:00 | — | Olympéa | "Você entra, e ninguém pergunta quem é." | — | R$80,00 |

**Olympéa 20:00 não chegou — lacuna.** A frase e o preço acima são do encaminhamento, não de um arquivo recebido; o card da Olympéa precisa ser refeito ou reenviado antes de postar.

#### Royal Blend Nero — story avulso

- `~/workspace/qc/carrossel/royal-blend-nero/story-tweet-ce7a8e27.jpg` (720x1280): bolinha com o frasco Nero, "Tem cheiro que chega antes de você." — **sem subfrase de notas e sem linha de preço na arte**. Royal Blend Nero, R$380, 100ml Extrait de Parfum, em estoque (qty 1), no site fabiana.eu.org/perfume/arabe-royal-blend-nero. O preço/ml vem do encaminhamento, não do card.

### Referências exatas de QC — Tipo 1 (o que chegou vs. o que faltou)

- Chegaram 13 cards (8 iniciais + 4 de 29/11 + 1 avulso do Nero). O 8º card inicial é duplicata exata do 1º (mesmo SHA256).
- **Nero: só 1 story-tweet chegou no disco** (`story-tweet-ce7a8e27.jpg`). O encaminhamento do Royal Blend Nero falava em 5 stories modelo tweet (nero-story-01 a 05) — as stories 2–5 **não estão no disco**. Não afirmar que existem.
- Olympéa 29/11 20:00 não chegou (ver tabela acima).
- Nomes na coluna "Perfume" são os nomes de catálogo (identificação do produto); na arte e na copy não usar nome de grife designer (regra 6).
- Não confundir com os tweets emocionais (Tipo 2): aqueles são carrossel, fundo branco, sem foto de produto e sem preço. O story tweet VENDE: tem perfume, frase, notas e preço.

### TIPO 2 — Tweet simples / emocional (carrossel)


### Formato

- **Carrossel feed 1080x1350 (4:5), JPEG.** Prometido: 5 slides por post. **Recebidos: 4 slides por post, exceto 07/12, que está completo com 5** (o slide 5 chegou numa mensagem de correção).
- **Último slide de cada post (slide 5): "Manda para aquela amiga que precisa ler isso hoje."** É o fechamento padrão da série.

### Layout (todos os slides iguais)

- **Fundo forte em rotação (§3.1)** — não mais branco fixo. Cores do texto seguem o contraste do §3.1 (azul-marinho #102030 sobre branco; branco #FFFFFF sobre fundos escuros).
- **Topo esquerdo: avatar em círculo** — foto da dona (mulher de cabelos escuros), sem borda dourada — ao lado, "MAISON de MiMi" em sans bold azul-marinho escuro e, abaixo, "@maison.demimi" em sans cinza.
- **Linha horizontal cinza bem clara (#E8E8EA)** abaixo do cabeçalho, atravessando quase toda a largura (y ~252/1350, ~19% da altura).
- **Texto grande, serifado, azul-marinho bem escuro, alinhado À ESQUERDA** (não centralizado), uma frase emocional por slide, ocupando a metade inferior do slide com muito espaço em branco acima. Sem foto, sem preço, sem produto.
- **Hierarquia de tamanho verificada nas imagens: o slide 1 (gancho) usa a serifada grande e mais pesada; os slides 2–5 usam a serifada menor e mais leve.**
- Tom: acolhimento, sem venda direta no slide. A venda fica na legenda/CTA, não na arte.

### Conteúdo real aprovado — série 01–07/12 (29 slides, todos lidos e transcritos das imagens)

Referências: `~/workspace/qc/carrossel/tweet-emocional-01-12/` a `.../tweet-emocional-07-12/`.

- **01/12** (4 slides; em espera — o encaminhamento diz que o Conselhos Tóxicos já estava agendado para 01/12 às 12:30 e este só iria ao ar se o slot fosse trocado):
 1. "Você já sobreviveu a todos os seus dias difíceis."
 2. "Todos. Sem exceção. Você está aqui."
 3. "O dia que parecia o fim virou só uma história que você conta."
 4. "Você é mais forte do que o dia em que duvidou disso."
- **02/12** (4 slides; agendado 02/12 12:30, segundo o encaminhamento):
 1. "Você não precisa dar conta de tudo hoje."
 2. "A lista pode esperar. Você não pode."
 3. "Fazer o que dá, hoje, já é o suficiente."
 4. "O mundo não desaba porque você respirou."
- **03/12** (4 slides; agendado 03/12 12:30, segundo o encaminhamento):
 1. "Descansar também é produzir."
 2. "O corpo não é máquina. E você não é a sua produtividade."
 3. "Quem descansa bem, volta melhor."
 4. "A pausa não é o prêmio do cansaço. É o começo do fôlego."
- **04/12** (4 slides; agendado 04/12 12:30, segundo o encaminhamento):
 1. "A mulher que você admira também já se sentiu pequena."
 2. "Ela só não contou. Ninguém conta."
 3. "A confiança que você vê nela foi construída no mesmo medo que você sente."
 4. "O primeiro passo dela também tremeu."
- **05/12** (4 slides; agendado 05/12 12:30, segundo o encaminhamento):
 1. "Não é egoísmo se escolher."
 2. "Você não precisa se esgotar para provar que ama."
 3. "Quem te ama de verdade não quer você vazia."
 4. "Se escolher é o que sobra quando você se dá demais."
- **06/12** (4 slides; agendado 06/12 12:30, segundo o encaminhamento):
 1. "A sua história não cabe na régua dos outros."
 2. "Comparar o seu capítulo 3 com o capítulo 20 de alguém é injusto com você."
 3. "O tempo dela não é o seu. E o seu não está errado."
 4. "Você está exatamente onde a sua história precisa estar."
- **07/12** (5 slides — completo; o slide 5 chegou numa mensagem de correção, arquivo `slide-05-correcao-ffdb6851.jpg`):
 1. "Tem dias que o abraço que a gente precisa é o nosso mesmo."
 2. "Se acolher não é fraqueza. É o começo de tudo."
 3. "Você merece o mesmo carinho que dá a todo mundo."
 4. "Hoje, seja gentil com você."
 5. "Manda para aquela amiga que precisa ler isso hoje."
 - Legenda: "Para quem precisava ler isso hoje. Manda para aquela amiga. 🤍 #carinho #seutempo #acolhimento"
 - **O encaminhamento diz que está agendado para 07/12 às 12:30 — registre isso como afirmação do encaminhamento, não como ação verificada aqui.** O mesmo vale para os horários de 02–06/12 acima: são afirmações dos encaminhamentos, não agendamentos verificados neste workspace.

**Lacuna:** o slide 5 (fechamento "Manda para aquela amiga...") não chegou para os posts de 01 a 06/12 — só o 07/12 o tem. Não copiar o slide do 07/12 para os outros sem confirmar com o dono: cada post tem seu próprio slide 5.

### Padrão de copy/legenda/CTA — Tipo 2

- Legenda padrão: "Para quem precisava ler isso hoje. Manda para aquela amiga. 🤍" + hashtags por tema:
 - 02/12: #leveza #seutempo #respira
 - 03/12: #descanso #seutempo #pausa
 - 04/12: #confiança #seutempo #coragem
 - 06/12: #seutempo #suaHistoria #semcomparacao
 - 07/12: #carinho #seutempo #acolhimento
 - 01/12 e 05/12: hashtags não informadas nos encaminhamentos — **lacuna, perguntar ao dono**.
- Observação: a descrição de metadados de um dos arquivos contém o superlativo "a maior referência em perfumes árabes e importados" — é metadado, não texto visível no post. Não transformar metadado em frase do post.

### Padrão de copy/legenda/CTA — Tipo 1

- Frase curta, uma por card, vendendo a sensação ("O cheiro do primeiro encontro.", "Ele passa e o cheiro fica.").
- Preço e ml sempre visíveis no card e conferidos contra o site/loja antes de postar.
- CTA padrão da casa: site fabiana.eu.org / WhatsApp (11) 95854-6078 — confirmar com o dono qual CTA vale para cada card, não inventar.

### Como criar um post novo


### Novo story tweet (Tipo 1)

1. Pedir ao dono: foto real do produto, frase curta, notas reais, preço e ml conferidos, e o horário de postagem.
2. Escolher o fundo: próximo da rotação (§3.1) — conferir o fundo do último Tweet em POSTADOS.json/.md; nunca repetir o anterior.
3. Montar o card 720x1280 no layout da bolinha dourada, com a foto real no padrão J'adore.
4. Conferir preço/ml contra o site antes de fechar.
5. Aplicar os metadados da MiMi (Regra nº 3), conferir contra as referências, registrar o fundo usado em POSTADOS.json/.md e no log do §3.1, e enviar ao dono para aprovação. Nada é publicado sem ele aprovar.

### Novo tweet emocional (Tipo 2)

1. Pedir ao dono: o tema do dia, as 4 frases em ordem + o slide 5 de fechamento, e a legenda com hashtags. Não escrever as frases por conta própria.
2. Escolher o fundo: próximo da rotação (§3.1) — conferir o fundo do último Tweet em POSTADOS.json/.md; nunca repetir o anterior.
3. Montar 5 slides no layout tweet, uma frase por slide, fechando com "Manda para aquela amiga que precisa ler isso hoje."
4. Conferir ortografia e que as frases são as do dia certo.
5. Aplicar os metadados da MiMi (Regra nº 3), conferir contra as referências, registrar o fundo usado em POSTADOS.json/.md e no log do §3.1, e enviar ao dono para aprovação. Nada é publicado sem ele aprovar.

### O que perguntar ao dono quando faltar dado

- Foto real do produto (Tipo 1) — sem ela, parar (Regra nº 0).
- Frase, notas, ml e preço conferidos (Tipo 1) — nunca inventar.
- Frases do dia + hashtags (Tipo 2) — nunca escrever por conta própria.
- Data/horário de postagem e qual CTA usar — nunca agendar a partir de afirmação de encaminhamento sem ele confirmar.

### Divergências encontradas (imagens vs. skills antigas)


Registradas na verificação visual de 2026-11-30, ao consolidar esta skill:

1. **Subfrases e preços do lote inicial (Tipo 1) não estavam transcritos na skill `stories-tweet`** — ela dizia que os preços/ml dos 8 "não foram transcritos no catálogo — lacuna". Agora estão transcritos das imagens (tabela acima): 212 VIP Rosé R$75, Khamrah Dukhan 100ml R$375, Libre Intense R$75, Bad Man Elixir R$80, Yara Rosa R$85, Good Girl R$85, Nero R$380.
2. **Subfrases da Lira e do Sauvage (29/11) também não estavam na skill antiga** — agora transcritas: Lira "Bergamota, romã, baunilha e caramelo."; Sauvage "Pimenta e lavanda — o fresco que dura o dia inteiro."
3. **O card avulso do Nero (`story-tweet-ce7a8e27.jpg`) não tem subfrase de notas nem linha de preço na arte** — a skill antiga listava o preço R$380 como dado do card; na verdade o preço vem do encaminhamento. A segunda frase do Nero ("Elegante, misterioso e sedutor." / "Noz-moscada, maçã e canela." / R$380) é o card do lote inicial (`1000473231_1_fdel.jpg`), não um segundo card avulso.
4. **Dourado medido #CBAD51 (mediana), não ~#C9A227** — o valor ~#C9A227 era uma estimativa; a amostragem de pixels deu mediana (203, 173, 81) = #CBAD51, pico do histograma #D0B050.
5. **Tipo 2: o slide 1 (gancho) é maior e mais pesado que os demais** — a skill `tweet-emocional` descrevia todos os slides como "texto em serifada escura, grande"; verificado nas imagens: slide 1 em serifada grande e pesada, slides 2–5 em serifada menor e mais leve.
6. **Slide 5 do 07/12:** a skill antiga dizia que ele "tinha chegado com o caminho do arquivo de 05/12" — o arquivo correto no disco é `slide-05-correcao-ffdb6851.jpg`, conferido visualmente: "Manda para aquela amiga que precisa ler isso hoje."
7. **Nero — stories 2–5 do encaminhamento não estão no disco** (ver "Referências exatas de QC — Tipo 1"). Não afirmar que existem.
## 4. Regras do QC que se aplicam


- **Regras nº 0–4 do QC:** imagem modelo, padrão J'adore (capa/notas/detalhe/causa), nunca colagem, metadados da MiMi, imagem não se movimenta em vídeo — ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` (§0, §1, §9, §7/§10) e na skill `qc` antes de criar.

### Outras regras que valem aqui

- Nunca inventar frasco, notas, ml, preço ou frase. Nunca publicar sem aprovação do dono.
- Regra 6 da MiMi (BRAND-CONTEXT): nunca usar nome de marca designer em post de Brand Collection; nunca pedir "comenta X que eu te mando o link" (PROIBIDO — regra 6, sem exceção).

## 5. O que NÃO fazer


- **Tipo 1:** foto de perfume fora do padrão J'adore, frasco distorcido/cortado, colagem (Regras nº 1 e 2); bolinha sem borda dourada ou com foto inventada; frase com erro de ortografia; preço ou ml diferente do verificado; perfume errado no card; card da Olympéa (ou qualquer outro) "completado" por invenção sem o arquivo ter chegado; metadado de IA ou metadados da MiMi ausentes (Regra nº 3).
- **Tipo 2:** fundo fora da rotação do §3.1 ou igual ao do Tweet anterior; texto sem contraste com o fundo (ex.: azul-marinho sobre azul-marinho, cinza claro sobre branco); cabeçalho tweet ausente ou errado, texto centralizado (tem que ser à esquerda), frase com erro de ortografia ou fora da serifada; frase inventada ou trocada de dia; slide 5 "emprestado" de outro dia sem confirmação; preço, produto ou venda direta dentro da arte — esta série não vende no slide; metadado de IA ou metadados da MiMi ausentes (Regra nº 3).
- **Nos dois tipos:** texto escrito dentro da imagem gerada (Regra nº 0 — o texto é composto depois, no builder).

### Conflito encerrado — CTA "comenta PERFUME para DM" (PROIBIDO)


CTA "comenta X que eu te mando" é PROIBIDO pela regra 6 (BRAND-CONTEXT §6). Não usar "comenta PERFUME para DM" nem nenhuma variação. A nota central em `viral-mundial/SKILL.md` registra o histórico; a decisão é esta: proibido.

Ver também: nota única do viral da semana em `~/workspace/custom-skills/viral-mundial/SKILL.md` (seção "Nota — O que viralizou esta semana (24–30/11/2026)").

## Relacionadas

`tweet-fundo-fixo` (dono da rotação de fundos e do registro) · `stories-tweet`/`tweet-emocional` (ponteiros) · `sistema-cores-60-30-10`

## Enriquecimento operacional (13/12/2026)

### Criar Tweet novo: conteúdo aqui, montagem no dono do fundo
1. Tipo pela função: Tipo 1 vende (foto real na bolinha, frase, notas, preço só em estoque — comando 31); Tipo 2 acolhe (5 slides emocionais, sem produto/preço — comando 32). Não misturar as funções.
2. Fundo e técnica são de `tweet-fundo-fixo` (casa única da rotação e do log): ler lá, nunca registrar fundo só aqui — cópia desatualizada já gerou erro nesta skill.
3. Frase inédita conferida no POSTADOS e nos últimos 7 dias: texto repetido mata o formato (diagnóstico 101: mesmo Tweet 9x em 7 dias). Tipo 2 fecha com "Manda para aquela amiga que precisa ler isso hoje.", slide 5 próprio de cada dia.
4. Lacuna não se completa por invenção: card que não chegou (Olympéa 29/11) e stories do Nero que não estão no disco são refeitos da foto real ou ficam fora.

### Exemplo da casa
Tipo 1 com Flower (25ml, R$75, em estoque — conferir catálogo; rosa bulgária, violeta de Parma, baunilha): frase de sensação nova, subfrase só com notas do catálogo, linha de preço conferida no dia. Esgotou: card não volta com preço.

### Erros a evitar
- Fundo repetido/fora da rotação, texto centralizado no Tipo 2 (é à esquerda), contraste errado no fundo escuro.
- Duplicata exata postada como nova (card Nero repetido, mesmo SHA256), preço/ml divergente, metadado de IA.

### Aceite
Tipo certo, frase inédita, fundo registrado no dono + POSTADOS, QC/metadados ok, aprovação do dono.

## Mescla dupla nota-cor (27/12/2026)
Este formato aceita a camada dupla nota-cor (`viral-diario-mimi`
tipo 27.1, paletas em `sistema-cores-60-30-10`): fundo na dupla em rotação, contraste do texto conferido. Texto só
topo, frasco real apoiado/integrado, preço nunca em tela, nunca
repetir dupla em slides seguidos.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
