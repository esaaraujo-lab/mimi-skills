# Regras de classificação de ganchos (Instagram — MiMi)

Extração de features e heurísticas de pontuação que
`instagram-claude/extrator-ganchos` usa para mapear um post a uma das 10
fórmulas em `formulas-ganchos.md`. Adaptado de
`ig-hook-extractor/references/classification-rules.md` (sergebulaev/instagram-skills, MIT).

## Passo 1: detectar a superfície

| Sinal | Superfície |
|---|---|
| Uma foto + legenda | imagem única (olhar IG1–IG4) |
| 2–10 imagens empilhadas, pontos de deslize | carrossel (olhar IG5–IG8) |
| Vídeo vertical com áudio | Reel (olhar IG9–IG10) |

A URL ajuda: `/reel/` é Reel; `/p/` é imagem única ou carrossel (o app
distingue pelos pontos — pergunte ao Elton).

## Passo 2: extrair as features do gancho

### Ganchos de legenda (primeiros ~125 caracteres)

| Feature na primeira linha | Fórmula |
|---|---|
| Número ímpar e preciso + promessa de "rouba isso / aqui está como" | IG1 Resultado com número |
| Afirmação direta que contradiz o conselho comum | IG2 Verdade contrária |
| Momento compartilhado específico, sem setup, sem número | IG3 Abertura identificável |
| Marcador de tempo em 1ª pessoa + custo admitido ou surpresa | IG4 Mini-história confissão |

### Ganchos de carrossel (slide 1 + estrutura)

| Feature | Fórmula |
|---|---|
| Slide 1 promete N itens numerados; corpo é um item por slide | IG5 Lista numerada |
| Slide 1 mostra o "depois"; slide 2 o "antes"; corpo são os passos | IG6 Antes/depois |
| Slides do corpo pareiam "Mito:" com "Verdade:" | IG7 Mito x verdade |
| Slide 1 nomeia um framework; último slide resume tudo em um | IG8 Framework |

### Ganchos de Reel (primeiros 1–3 segundos)

| Feature | Fórmula |
|---|---|
| Interrupção de padrão / loop aberto em texto na tela, sem intro lenta | IG9 Interrupção de padrão |
| "Como eu {resultado} em {prazo}" + passos rotulados | IG10 Como eu fiz |

## Passo 3: pontuar a confiança

- **Alta (0,8+):** o gancho casa limpo com o esqueleto de uma fórmula e o corpo segue a estrutura.
- **Média (0,5–0,8):** o gancho serve mas o corpo é frouxo, ou duas fórmulas se sobrepõem (comum: IG1 e IG10 usam resultado + passos). Devolva as 2 melhores.
- **Baixa (abaixo de 0,5):** sem encaixe limpo. Descreva a estrutura literalmente e sugira a fórmula mais próxima como ponto de partida.

Quando duas servirem, o desempate é o **objetivo principal** (abaixo) e a
superfície: um resultado só em legenda é IG1; o mesmo resultado num Reel com
passos é IG10.

## Passo 4: nomear o objetivo principal

Deduza o que o original otimizou pela estrutura e pelo fecho:

| Fecho / estrutura | Meta provável |
|---|---|
| "salva isso", lista, framework, como fazer | saves |
| "manda para..", tese contrária ou payoff de mito | compartilhamentos |
| momento identificável, pergunta, confissão | comentários |
| prova de transformação, "me segue para.." | follows |

## Passo 5: montar o modelo em branco

Copie o esqueleto da fórmula casada em `formulas-ganchos.md`, mantenha a
estrutura de slots e rotule os slots para o tema da MiMi — voz da Fabiana, 1ª
pessoa. Retire qualquer defeito que o original tinha (não propague um
aglomerado de vocabulário de IA nem um bloco de 30 hashtags no modelo; um
único travessão no original está ok). **MiMi:** o modelo nunca traz CTA
"comenta X" (regra 6) nem número inventado — o slot de número só se preenche
com dado real do catálogo.

## Passo 6: auditar a fonte

Sinalize, para o Elton não copiar:

- travessões acima de cerca de um por 100 palavras; travessões entre orações
- aglomerado de vocabulário de IA (3+ marcadores num parágrafo)
- 20–30 hashtags enfiadas no topo
- isca de engajamento ("comenta SIM", "marca 3 amigas")
- gancho que só faz sentido depois do "mais"
- **MiMi:** CTA "comenta X que eu te mando" (proibido pela regra 6), menção a marca de designer, preço de perfume esgotado
