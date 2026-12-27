---
name: instagram-claude-reaproveitamento
description: Transformar uma peça que a MiMi já tem em uma semana de reels e carrosséis nativos do Instagram — 1 peça vira 5–7 posts. Pega um carrossel v5, um tweet, um roteiro ou uma legenda e reconstrói a entrega para outro formato, com novo gancho antes do corte de 125 caracteres. Use para reaproveitar conteúdo próprio. Não escreve do zero (use legenda ou carrossel).
---

# Reaproveitamento — instagram-claude/reaproveitamento

> Fonte: `ig-repurposer` de sergebulaev/instagram-skills (MIT, 1.007 estrelas), adaptada à MiMi.

## Regras da MiMi (valem por cima de tudo aqui)

- **Regra nº 0 — foto real do produto:** reaproveitar nunca é gerar imagem nova do nada — a peça reaproveitada usa a foto real do perfume da peça original (ou outra foto real anexada); sem foto modelo, parar e avisar.
- **Sem marca de designer:** a peça nova não cita marca de designer nem compara com ela.
- **Sem preço quando esgotado:** se a peça original tinha preço e o perfume esgotou, a nova sai sem preço (conferir no `catalogo-perfumes`).
- **CTA "comenta X que eu te mando" PROIBIDO pela regra 6:** se a peça original tinha esse CTA, ele é removido na reconstrução. CTA da MiMi: salvar / marcar uma amiga / WhatsApp (11) 95854-6078.
- **Metadados MiMi (Regra nº 3):** toda imagem/vídeo novo leva os metadados da MiMi.
- **Regra anti-repetição:** reaproveitar NÃO é republicar igual — conferir `~/workspace/qc/POSTADOS.md` / `POSTADOS.json` antes: novo gancho, novo ângulo, nova cor/CTA; o que já foi postado naquele formato não volta igual.
- **Visual:** fundo azul forte escuro #1A2E5A + sistema 60-30-10.
- **Nunca inventar os detalhes:** as regras abaixo pedem número, data e nome concretos porque é isso que separa um post real de um gerado. Tire do que o dono disse ou da peça original. **Não invente cifra, data, nome ou resultado, nem suavize uma afirmação vaga num número plausível.** Sem dado concreto, pergunte uma vez; se continuar sem, corte a afirmação em vez de enfeitar. Um número inventado publicado é uma retratação; um número ausente é só um post mais fraco.
- **Nada publica sozinho:** a peça reaproveitada passa no `qc` e espera a aprovação do dono (marcador em `~/workspace/qc/aprovacoes/`). Publicação é pelo `instagram-cli`, nunca por Publora ou API paga.

## Quando usar

- "Transforma esse carrossel v5 num reel / numa semana de posts"
- "Reaproveita esse tweet / essa legenda / esse roteiro no Instagram"
- "Essa peça funcionou, faz mais dela em outro formato"
- "Tenho uma ideia bruta em outro formato, deixa nativa aqui"

Não serve para rascunho de página em branco (use `legenda` para legenda única,
`carrossel` para carrossel slide a slide) nem para revisar um rascunho que já é
do Instagram (use `qc`).

## Como funciona

**Voz da Fabiana primeiro (em todos os rascunhos).** A voz é a definida no
BRAND-CONTEXT: Fabiana, 1ª pessoa, Moça dos Perfumes. Nada de humanizador
genérico — o `ig-humanizer` do original foi descartado na adaptação (a voz é a
dela, não um genérico).

1. **Pegue a fonte.** Qualquer formato da MiMi: carrossel v5, tweet, legenda, roteiro de reel, story, texto de série (5 mentiras, conselhos, curiosidades). Peça a fonte, a mídia que já existe (o Instagram exige imagem ou vídeo) e a meta (saves / compartilhamentos / comentários / follows) se não foi dada.
2. **Extraia a espinha.** Tire a casca do formato original e fique com a única afirmação, a única história ou o único número que vale guardar. A maioria dos reaproveitamentos falha porque guarda as palavras em vez do ponto.
3. **Escolha o recipiente.** Uma afirmação ou um número → legenda única. Um ensino, uma lista ou uma construção → carrossel, um ponto por slide (estrutura para `carrossel`, gancho no slide 1 até o slide de payoff). Um vídeo longo → carrossel que entrega o payoff, não um resumo.
4. **Re-ganche para o corte.** O Instagram esconde tudo depois de ~125 caracteres atrás do "mais". A primeira linha (ou o slide de gancho) tem que carregar o soco inteiro sozinha. O gancho da fonte quase nunca sobrevive; escreva uma primeira linha nova com uma fórmula 2026 (ver `extrator-ganchos/references/formulas-ganchos.md`), escolhida pela meta.
5. **Reencaixe o formato.** Legenda escaneável, linhas curtas, espaço entre os beats. Carrossel: uma ideia por slide, sem muralha de texto. Corte o tecido conectivo da fonte; o Instagram recompensa o payoff adiantado.
6. **Tire os artefatos de outra plataforma.** Remova "link na bio" trazido de outro lugar, "se inscreve", "leia mais abaixo",  que só existem lá, numeração de thread e qualquer "como eu escrevi no LinkedIn". Um post reaproveitado não admite que foi reaproveitado.
7. **Lembrete de mídia.** O Instagram rejeita post só de texto. Confirme a imagem, o vídeo ou o conjunto de slides (foto real do produto, Regra nº 0). Legenda sem mídia não é publicável.
8. **Hashtags no fim.** Passe o tema para `hashtags` ou aplique um conjunto dimensionado de 3–5 (ver `instagram-claude/hashtags/SKILL.md`). Um bloco só no FIM da legenda ou no primeiro comentário, nunca muralha no meio do texto.
9. **Cartão de aprovação.** Mostre: fonte → mapeamento para o Instagram (o que virou o quê), o recipiente (legenda única ou carrossel de N slides), a fórmula usada, o gancho (sinalize se passar de 125 caracteres), o conjunto de hashtags, a mídia a anexar, a meta principal. Sem aprovação do dono, nada vai ao ar.
10. **Na aprovação.** A peça vai para o `qc` e, aprovada, é publicada/agendada pelo `instagram-cli` (ver hub). Registre em `POSTADOS.json` + `.md`.

## A semana a partir de 1 peça (o padrão da MiMi)

Uma peça forte vira 5–7 posts na semana, cada um num recipiente diferente e
com gancho próprio — nunca o mesmo texto colado em outro formato:

| Dia | Recipiente | O que muda |
|---|---|---|
| 1 | Carrossel v5 (a peça original) | a fonte |
| 2 | Reel 15–30 s (IG9 ou IG10) | o payoff em vídeo, gancho nos 2 primeiros segundos |
| 3 | Tweet / story tweet | a afirmação central em 1–2 linhas |
| 4 | Legenda única + foto do perfume | a história por trás do número, em 1ª pessoa |
| 5 | Carrossel curto (3–5 slides) | um ângulo só da peça original, aprofundado |
| 6 | Story (3–5 frames) | a pergunta + a resposta em frames |
| 7 | Carrossel verdade+mentira ou conselho | o mesmo tema, virado em série da Moça dos Perfumes |

## Regras de encaixe nativo (fonte → Instagram)

- **Carrossel longo → Reel:** o payoff primeiro, não o resumo cena a cena. O Reel entrega a resposta; o carrossel fica como referência salva.
- **Tweet / thread → legenda ou carrossel:** um tweet vira legenda; uma thread vira carrossel, um tweet por slide com seu próprio microponto. Tire  e numeração.
- **Legenda longa → carrossel:** a estrutura vira slides, um ponto por slide, slide de gancho primeiro, slide de payoff por último. Não cole a peça inteira numa legenda.
- **Roteiro de vídeo → carrossel do payoff:** lidere com o payoff do vídeo, não com a intro. Monte o carrossel em torno de "o que eu descobri", não de um resumo cena a cena.
- **Série (mentiras/conselhos) → reel:** um item da série vira o gancho do Reel; a série completa fica no carrossel.

## Regras duras

- Mantenha a **afirmação e os fatos** da fonte intactos. Reaproveitar muda a entrega, nunca o sentido nem os números.
- A primeira linha nova (ou o slide de gancho) tem que parar a rolagem sozinha antes do corte de 125 caracteres. Se precisar da segunda linha, reescreva.
- Nunca cole a fonte na íntegra e apare. Reconstrua o gancho e o ritmo a partir da espinha.
- Um número específico onde a fonte oferecer um. Mantenha-o — sem inventar.
- Hashtags dimensionadas de 3–5 num bloco só no fim, nunca 30 e nunca no meio da legenda.
- Mídia é obrigatória. Nunca apresente uma legenda reaproveitada como pronta para postar sem lembrar de anexar a imagem, o vídeo ou os slides.
- Não empurre o produto. No máximo uma menção natural.
- **Novo gancho, novo ângulo, nova cor/CTA** — reaproveitar não é republicar igual (anti-repetição).

## Anti-padrões (a skill recusa)

- Copiar e colar a fonte com edições leves (isso não é reaproveitar).
- Manter os artefatos da plataforma de origem ("link na bio", "se inscreve", , numeração de thread).
- Gancho que só faz sentido depois do corte de 125 caracteres.
- Muralha de hashtags no meio da legenda em vez de um bloco no fim.
- Apresentar legenda sem mídia como pronta para postar.
- Primeira linha em CAPS para dar intensidade. Carregue com a escolha das palavras.
- Travessões acima do teto (mais de cerca de um por 100 palavras), ou travessão trocado por ponto.
- Pontes de revelação ("O resultado?" / "A questão é..") e pilhas de frases curtas adicionadas na reescrita.
- Listas de regra-de-três sem detalhes.
- "Alavancar", "fundamentalmente", "game-changer", "subir de nível", "mergulhar".
- Clareza de meta ("eu postei isso originalmente em...").

## Skills relacionadas

- `legenda` — escrever uma legenda nova do zero.
- `carrossel` — estruturar o carrossel slide a slide (o reaproveitamento entrega as construções longas aqui).
- `hashtags` — montar o conjunto dimensionado de hashtags.
- `extrator-ganchos` — roubar a forma de um gancho que funcionou para re-ganchar a peça.
- `plano` — encaixar a semana reaproveitada na grade.
- `reels` — roteiro do Reel que nasce da peça.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
