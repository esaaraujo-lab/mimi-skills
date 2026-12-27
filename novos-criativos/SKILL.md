---
name: novos-criativos
description: Novos criativos da MAISON de MiMi — 8 formatos para diversificar feed e stories e as regras de texto que valem para todos os formatos.
---

# Novos Criativos — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


8 formatos novos para diversificar o feed e os stories. Todos seguem as Regras 0–4 do QC (foto real do produto, nunca colar, metadados MiMi, sem balanço/tremor em vídeo), sem nome de marca designer (só o nome do perfume), sem preço em perfume sem estoque, CTA proibido "comenta X" (usar salvar / marcar uma amiga / WhatsApp (11) 95854-6078). Dados (preço, ml, notas, estoque) SEMPRE do `catalogo-perfumes/CATALOGO.json`. Checar `POSTADOS.md` antes de criar.

## REGRAS DE TEXTO — valem para todos os formatos (o dono, 05/12/2026)

O texto confuso reprova a peça, mesmo com a foto certa. Regras duras:

1. **Uma ideia por slide.** Cada slide diz UMA coisa só. Nunca misturar ideia + preço + CTA no mesmo slide. Preço vai só no slide do perfume; CTA vai só no último slide.
2. **Frase curta.** Máx. 8 palavras na frase principal do slide. Se passou de 8, corta ou quebra em dois slides.
3. **Estrutura fixa do carrossel:** slide 1 = gancho (pergunta ou afirmação curta); slides do meio = uma ideia cada; último slide = CTA (um só: salvar, marcar uma amiga OU WhatsApp — nunca dois juntos).
4. **Voz da Fabiana, 1ª pessoa, direto.** "Eu uso assim", "Eu fico com esse". Nada de texto de anúncio genérico ("conheça", "descubra", "o melhor").
5. **Texto nunca nu sobre a foto.** Bloco amarelo #FFF3C6, contorno escuro ou faixa — ver `legendas-instagram/SKILL.md` (corpo mínimo 40 px a 720x1280, bold, máx. 2 linhas por legenda).
6. **Nada de jargão.** Sem "projeção", "sillage", "drydown" sem explicar em 3 palavras. Se a seguidora precisa pensar para entender, reescreve.
7. **Antes de gerar o slide, escrever a frase em voz alta.** Se soa como anúncio de shopping, descarta e reescreve.

## Formato 1 — Duelo: "Esse ou esse?"
Carrossel 1080x1350, 4 slides. Capa: os 2 frascos lado a lado + "Esse ou esse?" (gancho). Slide 2: perfume A — 1 frase sobre o cheiro + notas. Slide 3: perfume B — idem. Slide 4: veredito da Fabiana em 1 frase ("Eu fico com o... porque...") + CTA (salvar ou marcar amiga). Pares do mesmo clima (2 florais, 2 amadeirados, 2 para o calor).

## Formato 2 — 1 perfume, 3 ocasiões
Carrossel 1080x1350, 4 slides. Capa: frasco + "1 perfume, 3 ocasiões". Slides 2–4: uma ocasião por slide — trabalho ("2 borrifadas, discreto"), date ("3, nos pulsos"), noite ("4, reforça no cabelo"). Cada slide: ocasião + número de borrifadas + 1 motivo. Só perfume em estoque.

## Formato 3 — Guia de presente (Natal)
Carrossel 1080x1350, 5 slides. Capa: "Presente de Natal sem erro". Slides 2–5: um perfil por slide — mãe, amiga, namorada, ele — com 1 frase ("Para a mãe que...") + perfume + preço. Dezembro: prioridade máxima. Só perfume em estoque, com preço.

## Formato 4 — Adivinha o perfume
Carrossel 1080x1350, 4 slides. Slide 1: close no detalhe do frasco (rótulo escondido) + "Adivinha qual é?". Slide 2: pista 1 — 1 nota de saída. Slide 3: pista 2 — 1 nota de fundo. Slide 4: revelação (foto inteira + nome + preço se em estoque). Engajamento: palpite nos comentários.

## Formato 5 — Guia de aplicação: onde passar e quanto
Carrossel 1080x1350, 4 slides. Capa: "Você passa perfume errado". Slide 2: pontos de pulsação — 1 frase por ponto, e o que NÃO fazer (esfregar os pulsos). Slide 3: quantos sprays por ocasião (número + ocasião). Slide 4: 1 erro que mata a fixação + CTA salvar. O perfume-exemplo (em estoque) aparece só no slide 4.

## Formato 6 — Bastidores: chegou lote / unboxing
Reel 9:16, 720x1280, até 30s, ou story em 3 quadros. Abrir a caixa do lote, mostrar os frascos chegando, contar quantas unidades, Fabiana em 1ª pessoa ("chegou reposição do..."). Sem tremor/balanço (Regra nº 4). Só lotes reais, com foto/vídeo real da chegada.

## Formato 7 — Perfume da cliente (depoimento)
Story 720x1280 ou carrossel, 3 slides. Slide 1: print da conversa da cliente (com autorização, sem expor número/nome completo). Slide 2: o perfume que ela levou + 1 frase do porquê funcionou. Slide 3: Fabiana em 1ª pessoa agradecendo + CTA WhatsApp. Prova social real — nunca inventar depoimento.

## Formato 8 — Enquete do dia: você escolhe o próximo
Story 720x1280 com enquete nativa. Dois perfumes, a audiência vota; o vencedor vira o post do dia seguinte (carrossel v5 ou story). Registra o resultado no POSTADOS para não repetir o perdedor na mesma semana. Não usa API (enquete só no app) — montar o card e o dono posta pelo celular, ou vai pelo navegador.

## Regra de entrada na grade
Cada formato novo entra na grade mensal como tipo 20–27 (ver `TIPOS-POSTAGEM.md`). Peça-piloto de cada formato passa pelo QC antes de entrar na grade. Não repetir perfume no mesmo dia nem o mesmo formato 2 dias seguidos.

**Peças-piloto v2 NÃO aprovadas (o dono, 05/12/2026):** as 6 peças-piloto reescritas (v2) não foram aprovadas — ficam guardadas em `~/workspace/qc/gerados/novos-criativos/`, sem entrar na grade e sem postar. Ordem do dono (05/12/2026 20:56): remover o padrão usado — cada peça nova precisa de padrão visual novo, não repetir o J'adore.

## Relacionadas

`formatos-pesquisados` (formatos aguardando escolha) · `series-tematicas` · `legendas-instagram` (texto sobre foto) · `postados`

## Enriquecimento operacional (13/12/2026)

### Tirar um dos 8 formatos do papel sem repetir o piloto reprovado
1. Piloto v2 não aprovado é o ponto de partida: padrão visual novo por peça, nunca o visual J'adore repetido. Formato entra na grade (tipos 20–27) só depois de piloto aprovado no QC.
2. Regras de texto são a trava: 1 ideia/slide, frase ≤8 palavras, preço só no slide do perfume em estoque, CTA único no último, voz Fabiana lida em voz alta, jargão explicado ou fora.
3. Cada formato tem entrada real: duelo = 2 perfumes do mesmo clima; ocasiões/presente = só em estoque com preço; adivinha = detalhe real sem rótulo; bastidores/depoimento/enquete = material real com autorização, nunca inventado.
4. POSTADOS: perfume, gancho, paleta e CTA inéditos; não repetir perfume no mesmo dia nem formato 2 dias seguidos.

### Exemplo da casa
Formato 1 (duelo) com I Love J'adore (25ml, R$70, em estoque — conferir catálogo; pêra/jasmim/almíscar) × Yara Rosa (25ml, R$85, em estoque — conferir catálogo; frutas tropicais/orquídea/baunilha): capa "Esse ou esse?", 1 slide por lado com notas do catálogo, veredito da Fabiana + CTA marcar amiga.

### Erros a evitar
- Ressuscitar piloto v2 sem trocar padrão visual, texto nu sobre foto, dois CTAs no fechamento.
- Depoimento/enquete/lote inventados, enquete prometida via API (é nativa do app), preço em esgotado.

### Aceite
Piloto com padrão próprio aprovado, regras de texto conferidas slide a slide, QC/metadados ok, tipo registrado na grade.

## Remix em 5 lentes — ângulos novos de um material-fonte

> Fundido de `generate-fresh-ideas` por decisão do dono (13/12/2026); a skill genérica em inglês foi apagada e o útil ficou aqui, traduzido e adaptado. Fronteira: gancho novo sem fonte é `ganchos-virais`; mecanismo viral é `viral-mundial`; ideia de grade é comando 101/119 + `plano-postagem`. Aqui é só com fonte nomeada (post, artigo, citação, nota que o dono mandou).

Transformar a fonte em 5 conceitos derivados distintos — não resumo nem reescrita, ângulos genuinamente novos sobre o tema central. Entregar os 5 na primeira resposta, sem questionário prévio (perguntar plataforma/público/tom trava o impulso); fonte fina demais pra uma lente: pular a lente com 1 linha de motivo, sem enchimento. Sem fonte nenhuma: pedir o material em 1 pergunta focada em vez de inventar ângulo.

### As 5 lentes

1. **Contra o senso comum** — o contra-argumento defensável: "todo mundo diz X, mas o que manda é Y". Ex.: "Nem todo perfume caro dura mais" — J'adore (bc-007, R$70, 25ml; conferir catálogo), v5; verdade já aprovada (Mentira 1).
2. **História pessoal** — a Fabiana em 1ª pessoa, memória com virada e lição, nunca história inventada em nome dela. Ex.: "O cheiro que ficou daquele dia" — La Nuit Trésor, Tweet Tipo 2 ou reel narrado.
3. **Dado/evidência** — número só da fonte ou verificado na hora, com origem; sem isso, placeholder explícito de evidência a buscar. Nunca estatística inventada, nunca produto fora do catálogo como se fosse da loja. Ex.: demanda por gourmand respondida pelo Khamrah Dukhan do catálogo, com notas/fixação reais.
4. **Playbook prático** — passo a passo executável hoje, 3–4 passos concretos, sem "passo 1: tenha experiência". Ex.: Morning Routine com timestamps virando checklist.
5. **O que a fonte não viu** — o ponto cego adjacente. Ex.: a fonte fala dos perfumes em alta; ninguém fala dos esgotados — `carrossel-sem-estoque`, sem preço, CTA DM/WhatsApp.

### Procedimento

1. Ingerir a fonte e declarar a tese em 1 frase; listar fontes usadas no cabeçalho.
2. Gerar as 5 lentes, cada uma com perfume real do catálogo (conferir slug/preço/estoque/notas), formato MiMi e sinal buscado (comando 101).
3. Conferir POSTADOS: ângulo/perfume/tema repetido é refeito ou descartado; texto saturado não volta como "ideia nova".
4. Fechar oferecendo expandir 1 ângulo (1–5) pela skill do formato escolhido; rascunho espera aprovação do dono. Resumo/tradução pedidos direto não viram remix forçado.

**Erros a evitar:** resumir a fonte chamando de remix; história pessoal inventada; CTA "comenta X" herdado da fonte; contrarianismo inflamatório ou falso só pelo clique.

**Aceite:** 5 lentes distintas (ou pulo justificado), cada uma publicável sem sobrepor a outra, dados conferidos, fontes declaradas.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
