# Exemplos destrinchados (Instagram — MiMi)

Três destrinchamentos mostrando a saída que `instagram-claude/extrator-ganchos`
produz: uma legenda, um carrossel e um Reel. Legendas ilustrativas, adaptadas
ao nicho de perfumes da MiMi. Adaptado de
`ig-hook-extractor/references/examples.md` (sergebulaev/instagram-skills, MIT).

---

## Exemplo 1: legenda (imagem única)

**Legenda colada (primeira linha):**
> Guardei meu perfume na geladeira por 1 ano e ele perdeu o cheiro em 3 meses.

**Destrinchamento:**

- **Fórmula:** IG2 Verdade contrária (0,7) / IG1 Resultado com número (0,6). Os números puxam para IG1, mas o movimento é contrário ao senso comum (guardar na geladeira), então lê-se principalmente como IG2.
- **Superfície:** imagem única. A ideia inteira cabe na legenda; a imagem é o visual de apoio (foto real do frasco, Regra nº 0).
- **Gancho (primeiros 125 caracteres):** a ação contrária dita direto, com dois números reais que fazem pousar. Sem setup.
- **Fecho:** provavelmente uma linha com o motivo + pedido de save/envio.
- **Objetivo principal:** compartilhamentos. "Guardar na geladeira estraga" é ideia de enviar para uma amiga ("viu, eu falei").
- **Por que funcionou:** um contramovimento defensável + números duros é pronto para print. Os números antecipam o comentário "prova".
- **Modelo em branco (MiMi):**
  ```
  Eu {ação contrária com número real} e {resultado surpreendentemente melhor}.

  {A frase com o motivo de ter funcionado.}

  {Pedido de envio/save.}
  ```
- **Alertas:** nenhum no gancho. Confirmar que os números são reais antes de reutilizar — nunca inventar.

---

## Exemplo 2: carrossel

**Slides colados:**
> Slide 1: "5 erros que apagam o seu perfume antes do almoço (a maioria comete o nº 3)"
> Slides 2–6: um erro cada
> Slide 7: "os 5 em um slide. salva antes de sair de casa."

**Destrinchamento:**

- **Fórmula:** IG5 Lista numerada (0,9).
- **Superfície:** carrossel, 7 slides. Uma lista numerada de ensino ganha o espaço com um item por slide.
- **Gancho (slide 1):** a promessa (5 erros) + o loop aberto ("a maioria comete o nº 3") + o risco (o perfume apagar antes do almoço). Rende o deslize.
- **Corpo:** um erro por slide; o slide de resumo é o artefato isca de save.
- **Fecho (slide 7):** a lista condensada em um slide + pedido explícito de save.
- **Objetivo principal:** saves. Um slide de resumo condensado é feito para ser salvo.
- **Por que funcionou:** o loop força o deslize até o nº 3; o resumo de um slide faz o carrossel inteiro valer a pena guardar.
- **Modelo em branco (MiMi):**
  ```
  Slide 1: {N} {erros/dicas} que {risco específico}. (a maioria comete o nº {k})
  Slides 2..N-1: um item cada, nomeado, com exemplo concreto
  Slide N: os {N} em um slide. {pedido de save com motivo}
  ```
- **Alertas:** manter o item mais forte no começo da lista, não no último slide do corpo. Conferir `POSTADOS.json` antes de adaptar — erro/tema já usado não volta igual.

---

## Exemplo 3: Reel

**Primeiros 3 segundos colados:**
> Texto na tela: "você está passando perfume no lugar errado."
> Primeira fala: "o ponto certo é esse aqui, e dura o dia todo."

**Destrinchamento:**

- **Fórmula:** IG9 Interrupção de padrão (0,8).
- **Superfície:** Reel. O gancho é o texto do primeiro quadro + o loop aberto.
- **Gancho (primeiros 3 segundos):** uma afirmação que faz rolar para longe parecer perda, mais a promessa imediata de resolver. O texto na tela alcança quem assiste no mudo.
- **Corpo:** provavelmente a dica real de aplicação, cortes rápidos, rótulos na tela.
- **Fecho:** pedido de save ou follow; um último quadro que fecha o loop aumenta o re-assistir.
- **Objetivo principal:** compartilhamentos (um payoff "você está fazendo errado" é enviado) com saves em segundo plano se a dica for concreta.
- **Por que funcionou:** o primeiro quadro é uma interrupção de padrão; a retenção nos primeiros 3 segundos é o que rende o empurrão para não-seguidoras.
- **Modelo em branco (MiMi):**
  ```
  Primeiro quadro: "{uma afirmação que faz rolar para longe parecer caro}."
  Primeira fala: "{vai direto ao payoff, sem boas-vindas}."
  Corpo: a resposta real, rápida, com rótulos na tela.
  Fim: {pedido de save ou follow} + um último quadro que fecha o loop.
  ```
- **Alertas:** o Reel tem que pagar a afirmação rápido, senão o deslize machuca o alcance. A dica precisa vir do catálogo (pontos de aplicação, notas) — nada inventado.
