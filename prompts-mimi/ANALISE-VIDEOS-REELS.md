# Análise dos vídeos — Parte A: reels narrados (R1–R9)

> Detalhe de `ANALISE-VIDEOS.md`. Análise de 2026-11-30, medições em 2026-12-01 (-03). Preços/estoque do catálogo são o retrato da análise — conferir o catálogo atual antes de reutilizar. Prompts são reconstruídos/prováveis, não os originais; movimentos medidos não são opções para vídeos novos (Regra nº 4, salvo Ken Burns com easing do reel v2). Divergências e moldes de reutilização ficam no arquivo principal.

# PARTE A — Reels narrados (9 vídeos)

Três formatos foram encontrados nos reels, e o prompt provável muda entre eles:

- **Formato A — "Hero animada" (R1–R4):** UMA única imagem hero animada com zoom suave com easing (efeito Ken Burns, formato aprovado no reel v2) + narração em 2 falas. Duração 7,6–10,8 s. (O pan lento medido em alguns vídeos recebidos é registro do que já existe — não é opção para vídeos novos; ver Regra nº 4 no arquivo principal.)
- **Formato B — "Morning Routine / beats" (R5–R8):** 5–7 cenas/cards em sequência (capa → notas → detalhe → causa → pergunta → fechamento com preço), com progressão em % nos Morning Routines. Duração 24,3–30,9 s.
- **Formato C — "Corredor" (R9):** cena única cinematográfica sem narração — ver bloco R9.

---

## R1 — Euphoria

- **Arquivo:** `~/workspace/qc/reels/euphoria/reel-euphoria-7fabe415.mp4`
- **Duração / dimensões medidas:** 7,58 s · 720x1280 (9:16) · 24 fps · H.264 + AAC 44,1 kHz
- **Produto:** Euphoria — Brand Collection No. 097 (caixa roxa "DREAM BRAND COLLECTION — EUPHO — NO. 097"). Catálogo: #097 Euphoria, R$89, 25 ml, esgotado. O vídeo não mostra preço.
- **Descrição visual (frames):** plano único e estático durante todo o vídeo. Frasco de vidro rosa pálido em formato de gota/olho, tampa prateada cilíndrica, à esquerda; caixa roxa escura à direita, sobre duas placas de pedra bege travertino. Fundo bege claro e liso, luz suave de manhã, sem sombras duras — padrão J'adore. Nenhum elemento de nota visível no cenário. Câmera: zoom-in muito lento + leve pan para a direita ao longo dos 7,6 s; o frasco vai do centro-esquerda para o centro. Cores: bege, roxo escuro da caixa, rosa pálido do líquido.
- **Narração transcrita (confiança alta; logprob médio −0,30; prob. de não-fala 0,00; texto idêntico à legenda queimada):**
  - 0,00–4,88 s: "Euphoria. O cheiro que faz perguntarem o que você está usando."
  - 4,88–7,55 s: "Já te perguntaram que perfume é esse?"
- **Texto em tela:** só a legenda queimada (igual à narração). Nenhum título, preço ou marca d'água na imagem.
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do Euphoria No. 097 — Regra nº 0):* "Foto de produto do frasco Euphoria Brand Collection No. 097 com sua caixa roxa, frasco à esquerda e caixa à direita sobre placas de pedra bege travertino, fundo bege claro liso, luz suave da manhã, padrão J'adore, sem texto na imagem, frasco inteiro e legível."
  - *Vídeo (Veo Fast, 9:16, 7,6 s):* "Animar esta imagem hero com zoom-in muito lento e leve movimento de câmera para a direita, mantendo o frasco nítido o tempo todo; sem cortes, sem troca de cena, sem texto; narração feminina em português por cima."
  - *Storyboard (5 beats, aqui comprimidos em 1 cena + 2 falas):* gancho "o cheiro que faz perguntarem" → pergunta de engajamento "já te perguntaram que perfume é esse?".
- **Observações QC:** dentro do padrão (Regras 0–2 atendidas; metadados da MiMi presentes). Formato A.

## R2 — Flower by Kenzo

- **Arquivo:** `~/workspace/qc/reels/flower/reel-flower-16920d76.mp4`
- **Duração / dimensões medidas:** 10,79 s · 720x1280 (9:16) · 24 fps · H.264 + AAC 44,1 kHz
- **Produto:** Flower by Kenzo — Brand Collection (frasco alto e curvo, líquido verde-pálido; caixa branca com papoula vermelha e selo dourado). Catálogo: #216 Flower by Kenzo, R$75, 25 ml, em estoque. O vídeo não mostra preço.
- **Descrição visual (frames):** plano único. Frasco à esquerda, caixa branca à direita com papoula vermelha grande e haste verde; uma pétala vermelha caída na base; ao fundo, galhos secos desfocados e luz de janela à esquerda, sombras suaves de folhas na parede bege. Brilho/sparkle breve na tampa por volta de 1 s. Câmera: zoom-in lentíssimo, quase imperceptível; enquadramento estável. Cores: branco, bege, verde-pálido, vermelho da papoula como ponto de cor.
- **Notas no cenário:** papoula vermelha (na caixa e a pétala caída) — remete a rosa/violeta, as notas da narração.
- **Narração transcrita (confiança alta; logprob −0,28; prob. de não-fala 0,01; texto confirmado pela legenda queimada — o Whisper ouviu "Rose violeta", a legenda traz "Rosa e violeta"):**
  - 0,00–5,00 s: "O cheiro floral, suave e elegante que fica na memória."
  - 5,00–11,00 s: "Rosa e violeta: floral suave é o seu estilo ou você prefere marcante?"
- **Texto em tela:** só a legenda queimada (igual à narração).
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do Flower — Regra nº 0):* "Foto de produto do frasco Flower by Kenzo com sua caixa branca de papoula vermelha, frasco à esquerda e caixa à direita sobre superfície branca, fundo bege claro com galhos secos desfocados e luz de janela suave, pétala vermelha caída na base, padrão J'adore, sem texto na imagem."
  - *Vídeo (Veo Fast, 9:16, 10,8 s):* "Zoom-in lentíssimo sobre a imagem hero, com um brilho suave passando pela tampa no início; sem cortes, sem troca de cena; narração feminina em português por cima."
  - *Storyboard:* sensação ("floral, suave e elegante que fica na memória") → pergunta de engajamento ("floral suave é o seu estilo ou você prefere marcante?").
- **Observações QC:** dentro do padrão. Formato A.

## R3 — 212 VIP Rosé

- **Arquivo:** `~/workspace/qc/reels/212-vip-rose/reel-212-vip-rose-6fe8d092.mp4`
- **Duração / dimensões medidas:** 10,24 s · 720x1280 (9:16) · 24 fps · H.264 + AAC 44,1 kHz
- **Produto:** 212 VIP Rosé — Brand Collection No. 034 (frasco dourado de tampa esférica; caixa branca "DO YOU LOVE IT? YES, I DO — BRAND COLLECTION NO. 034"). Catálogo: #034 212 VIP Rosé, R$75, 25 ml, em estoque. O vídeo não mostra preço.
- **Descrição visual (frames):** plano único, cenário de festa: frasco dourado e caixa à direita sobre mármore branco; à esquerda, taça de champanhe rosé; ao fundo, espelho oval de moldura dourada, rosas cor-de-rosa desfocadas e luz quente. Câmera: pan lento para a direita e de volta, com leve zoom — o enquadramento "respira" ao redor do frasco sem cortar. Cores: dourado, branco, rosa-champanhe, verde suave das rosas.
- **Notas no cenário:** champanhe rosé (taça) e pêssego/rosas — as notas da narração.
- **Narração transcrita (confiança alta; logprob −0,32; prob. de não-fala 0,02; idêntica à legenda):**
  - 0,00–4,74 s: "Champanhe rosé no pulso. O brinde começa antes de você chegar."
  - 4,74–6,72 s: "Champanhe rosé e pêssego."
  - 6,72–10,22 s: "Festa assim é o seu estilo ou você prefere discreto?"
- **Texto em tela:** só a legenda queimada (igual à narração). O texto "DO YOU LOVE IT? YES, I DO" faz parte da caixa do produto, não é texto adicionado.
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do 212 VIP Rosé No. 034 — Regra nº 0):* "Foto de produto do frasco dourado 212 VIP Rosé com sua caixa branca 'DO YOU LOVE IT? YES, I DO', sobre mármore branco, taça de champanhe rosé à esquerda, espelho oval dourado e rosas cor-de-rosa desfocadas ao fundo, luz quente de festa, sem texto adicionado na imagem."
  - *Vídeo (Veo Fast, 9:16, 10,2 s):* "Movimento de câmera lento em arco/pan ao redor do frasco, sem cortes; o frasco permanece nítido e central; narração feminina em português por cima."
  - *Storyboard:* cena/ocasião ("champanhe rosé no pulso, o brinde começa antes de você chegar") → notas ("champanhe rosé e pêssego") → pergunta de engajamento ("festa assim é o seu estilo ou você prefere discreto?").
- **Observações QC:** dentro do padrão. Formato A.

## R4 — Good Girl

- **Arquivo:** `~/workspace/qc/reels/good-girl/reel-good-girl-d48cba78.mp4`
- **Duração / dimensões medidas:** 10,00 s · 720x1280 (9:16) · 24 fps · H.264 · **sem faixa de áudio (confirmado por ffprobe — nenhum stream de áudio)**
- **Produto:** Good Girl Stiletto — Brand Collection No. 126 (frasco preto em formato de salto alto com salto dourado; caixa preta/branca/dourada "BRAND COLLECTION NO. 126"). Catálogo: #126 Good Girl Stiletto, R$85, 25 ml, em estoque. O vídeo não mostra preço.
- **Descrição visual (frames):** câmera em órbita de 360° ao redor do frasco: começa de frente (frasco à direita, caixa à esquerda), gira até mostrar o verso do salto (salto dourado em leque) e a caixa de costas, e volta à posição inicial. Frasco sobre placa de mármore cinza; flores brancas de baunilha e favas de baunilha na base; fundo bege claro liso, luz suave. Cores: preto, dourado, branco, bege.
- **Notas no cenário:** baunilha (flores e favas) — remete a amêndoa/café/tuberosa da legenda.
- **Narração:** **não transcrita — não há áudio.** Só legenda queimada (2 linhas, visíveis nos frames):
  - "Amêndoa, café e tuberosa — o doce que não pede licença."
  - "Amêndoa e café: doce marcante assim é para o dia ou para a noite?"
- **Texto em tela:** só a legenda queimada. A caixa traz "e25ml 80%vol. 0.69FL.OZ." impresso.
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do Good Girl Stiletto No. 126 — Regra nº 0):* "Foto de produto do frasco Good Girl Stiletto preto com salto dourado e sua caixa preta e branca, sobre placa de mármore cinza, flores de baunilha e favas de baunilha na base, fundo bege claro, luz suave, padrão J'adore, sem texto na imagem."
  - *Vídeo (Veo Fast, 9:16, 10,0 s):* "Órbita lenta de 360° ao redor do frasco, mostrando a frente, o salto dourado e o verso, voltando ao enquadramento inicial; sem cortes bruscos, sem narração — vídeo legendado."
  - *Storyboard:* notas + sensação ("amêndoa, café e tuberosa — o doce que não pede licença") → pergunta de engajamento ("doce marcante assim é para o dia ou para a noite?").
- **Observações QC:** dentro do padrão; único reel sem áudio. A skill `reels-narrados` já registrava "Reel legendado. Preço/ml não informados" — confirmado: não há preço no vídeo, e o ml só aparece impresso na caixa (25 ml). Formato A, com órbita em vez de zoom.

## R5 — Bareeq Al Dahab

- **Arquivo:** `~/workspace/qc/reels/bareeq-al-dahab/reel-bareeq-al-dahab-665fafa6.mp4`
- **Duração / dimensões medidas:** 24,80 s · 720x1280 (9:16) · 30 fps · H.264 + AAC 44,1 kHz
- **Produto:** Bareeq Al Dahab — árabe, masculino, EDP 100 ml (cartão de notas no vídeo: "Masculino · EDP 100ml · Fixação de 8 a 10 horas"). Skill `reels-narrados`: R$257, 100 ml. O vídeo não mostra preço.
- **Descrição visual (frames, 6 beats com transições em dissolve granulada):**
  1. **Capa (0–~3 s):** título "BAREEQ AL DAHAB" em serifada no topo, frasco âmbar com tampa dourada + caixa preta e dourada sobre pedra bege, fios de açafrão espalhados; frase em itálico "O árabe luminoso que cheira a perfume caro" e "MAISON de MiMi" no rodapé. Luz quente, fundo bege desfocado.
  2. **Notas (~3–6 s):** card "AS NOTAS — TOPO: Laranja · Bergamota · Limão; CORAÇÃO: Oud · Caramelo · Patchouli; FUNDO: Incenso · Âmbar · Almíscar; Masculino · EDP 100ml · Fixação de 8 a 10 horas".
  3. **Detalhe (~6–10 s):** close do frasco sobre a pedra, açafrão na base, leve zoom.
  4. **Causa (~10–15 s):** card "O QUE ELE CAUSA — Para quem entra na sala e ilumina tudo." sobre o frasco desfocado.
  5. **Frasco aberto (~15–19 s):** frasco + caixa em plano mais aberto, luz quente lateral.
  6. **Fechamento (~19–25 s):** card "Laranja e bergamota: fresco luminoso — assim é para o dia ou para a noite?" sobre o frasco desfocado, "MAISON de MiMi" no rodapé.
- **Notas no cenário:** açafrão (fios vermelhos) ao redor do frasco — remete ao topo/coração dourado.
- **Narração transcrita (confiança alta; logprob −0,41; prob. de não-fala 0,07; 7 dos 8 segmentos idênticos à legenda — o Whisper trocou "Laranja" por "Laranjo", "Dourado" por "Dorado", "Oud" por "Oude" e "almíscar" por "almiçcar" por causa da trilha; a legenda confirma a forma correta):**
  - 0,00–2,70 s: "Laranja e bergamota abrem o dia."
  - 3,26–6,08 s: "Dourado na mão. O dia muda agora."
  - 6,58–10,16 s: "Oud e caramelo no coração, o doce que fica."
  - 10,66–14,96 s: "Incenso, âmbar e almíscar, a base que sustenta."
  - 15,38–18,26 s: "O cheiro luminoso que marca sem esforço."
  - 18,76–21,08 s: "Laranja, oud ou âmbar."
  - 21,32–22,38 s: "Qual chega primeiro?"
  - 22,76–24,64 s: "E o dia todo seu." ⚠️ **ressalva:** este último segmento não tem correspondência visível na legenda nos frames amostrados (1 frame/3 s); pode ser uma frase final falada sem legenda ou um artefato do Whisper sobre a trilha — **não usar como narração confirmada sem rever o trecho final do vídeo**.
- **Texto em tela:** títulos dos cards + legenda queimada (igual à narração, exceto a ressalva acima).
- **Prompt provável de geração:**
  - *Imagens (a partir da foto real do Bareeq Al Dahab — Regra nº 0):* 6 imagens no padrão J'adore adaptado ao árabe noturno/quente: (1) capa com frasco + caixa sobre pedra bege e açafrão; (2) card de notas; (3) close do frasco; (4) card "O QUE ELE CAUSA"; (5) frasco em plano aberto com luz quente lateral; (6) card de pergunta final. Todas sem texto na imagem gerada — o texto é composto depois, no builder.
  - *Vídeo (Veo Fast, 9:16, 24,8 s):* "Montar as 6 imagens em sequência com dissolves suaves e leve zoom em cada cena de produto; narração feminina em português vendendo o que o perfume causa, não o frasco."
  - *Storyboard (5 beats + fechamento):* topo ("laranja e bergamota abrem o dia") → coração ("oud e caramelo, o doce que fica") → fundo ("incenso, âmbar e almíscar, a base que sustenta") → causa ("o cheiro luminoso que marca sem esforço") → pergunta ("laranja, oud ou âmbar: qual chega primeiro?").
- **Observações QC:** dentro do padrão. Formato B (sem progressão em %). Divergência de registro: a skill `reels-narrados` resume as notas como "Laranja/bergamota/oud" — o card do vídeo traz a pirâmide completa (limão, caramelo, patchouli, incenso, âmbar, almíscar) e fixação "de 8 a 10 horas".

## R6 — Virada de Natal Coco

- **Arquivo:** `~/workspace/qc/reels/virada-natal-coco/reel-coco-virada-natal-e392452f.mp4`
- **Duração / dimensões medidas:** 24,32 s · 720x1280 (9:16) · 30 fps · H.264 + AAC 44,1 kHz
- **Produto:** Coco Mademoiselle — Brand Collection No. 021 (frasco quadrado de vidro âmbar claro, tampa branca; caixa branca "BRAND COLLECTION NO. 021"). Catálogo: #021 Coco Mademoiselle, R$80, 25 ml, **esgotado**. O vídeo não mostra preço.
- **Descrição visual (frames, progressão em % como os Morning Routines, 5 beats):**
  1. **0%:** frasco + caixa sobre pedestal branco, frutas/flores desfocadas flutuando (laranja, limão, rosa, jasmim, baunilha), fundo bege claro. "0%. Um dia comum. Nada de especial."
  2. **20%:** close do frasco com laranja, limão, rosa, jasmim e baunilha ao redor na base. "20%. O look de sempre. Simples assim."
  3. **40%:** transição com glitter dourado; frasco sobre tecido claro, elementos de festa. "40%. Mas hoje tem festa."
  4. **60%–80%:** frasco + caixa sobre pedra bege, árvore de Natal com bolas douradas à esquerda, flocos de neve caindo, luz quente. "60%. É hora de virar." / "80%. Laranja, jasmim e baunilha — o cheiro da festa."
  5. **100%:** mesmo cenário natalino. "100%. Pronta para a festa." — **sem card de preço/fechamento** (diferente de J'adore e Qaed, que fecham com preço + "Link na bio · Salve este post").
- **Notas no cenário:** laranja, limão, rosa, jasmim, baunilha, ramos de pinheiro, bolas douradas, flocos de neve.
- **Narração transcrita (confiança alta; logprob −0,28; prob. de não-fala 0,02; idêntica à legenda, com o Whisper ouvindo "jazmín" por "jasmim"):**
  - 0,00–3,32 s: "Zero por cento, um dia comum, nada de especial."
  - 3,80–7,60 s: "Vinte por cento, o look de sempre, simples assim."
  - 8,16–10,56 s: "Quarenta por cento, mas hoje tem festa."
  - 10,96–13,56 s: "Sessenta por cento, é hora de virar."
  - 14,12–19,16 s: "Oitenta por cento, laranja, jasmim e baunilha, o cheiro da festa."
  - 19,68–21,12 s: "Qual é o seu toque final?" ⚠️ **ressalva:** nenhuma pergunta-card foi capturada nos frames amostrados (1 frame/3 s) entre 80% e 100%; é provavelmente um card rápido ou uma fala sobre a cena de 80% — a narração em si tem confiança alta, mas o card correspondente não foi visto.
  - 21,66–24,22 s: "100% pronta para a festa."
- **Texto em tela:** porcentagens + frases em cada cena + legenda queimada (igual à narração).
- **Prompt provável de geração:**
  - *Imagens (a partir da foto real do Coco No. 021 — Regra nº 0):* 5 imagens no padrão J'adore com virada natalina: (1) dia comum, frasco + caixa com notas ao redor; (2) close do frasco com cítricos e flores; (3) transição de glitter para o clima de festa; (4) frasco + caixa com árvore de Natal, bolas douradas e neve caindo; (5) fechamento natalino. Sem texto na imagem gerada.
  - *Vídeo (Veo Fast, 9:16, 24,3 s):* "Sequência com progressão 0% → 20% → 40% → 60% → 80% → 100%, transição de glitter dourado na virada para a festa, flocos de neve caindo nas cenas finais; narração feminina em português."
  - *Storyboard:* rotina comum (0–20%) → virada (40–60%) → festa (80–100%).
- **Observações QC:** dentro do padrão; a ausência do card de preço é coerente com o produto estar esgotado no catálogo (não afirmar preço de produto sem estoque). Formato B (Morning Routine adaptado ao Natal).

## R7 — Morning Routine J'adore

- **Arquivo:** `~/workspace/qc/reels/morning-routine-jadore/reel-morning-routine-jadore-d7b924d7.mp4`
- **Duração / dimensões medidas:** 30,52 s · 720x1280 (9:16) · 30 fps · H.264 + AAC 44,1 kHz
- **Produto:** J'adore — Brand Collection No. 007 (frasco dourado de gargalo anelado e tampa esférica; pêra e jasmim). Catálogo: #007 I Love J'adore, **R$70**, 25 ml, em estoque, fixação até 8 h.
- **Descrição visual (frames, 7 beats com progressão em %):**
  1. **0%:** título "J'adore" em serifada, frasco + pêra + jasmim sobre pedra bege, fundo bege claro. "0%. Acorda. O dia ainda nem começou."
  2. **20%:** card "AS NOTAS — TOPO: Pêra · Melão · Magnólia, Pêssego · Mandarina · Bergamota; CORAÇÃO: Jasmim · Lírio-do-vale · Tuberosa, Freesia · Rosa · Orquídea · Ameixa; FUNDO: Almíscar · Baunilha, Cedro · Amora; 20%. Pêra e melão abrem o dia. Fixação de até 8 horas".
  3. **40%:** close do gargalo dourado com jasmim ao redor. "O frasco na mão. A manhã começa agora."
  4. **60%:** card "O QUE ELA CAUSA — 60%. Suave como seda, presente o dia todo."
  5. **80%:** frasco + pêra + jasmim em luz suave. "Jasmim, rosa e baunilha — o cheiro que fica."
  6. **Pergunta:** card "Qual é o último passo da sua manhã?"
  7. **100%:** frasco sobre seda bege/dourada. "100%. Um spray no pulso. Pronta para o dia." + "J'adore · **R$75** · 25ml / Link na bio · Salve este post".
- **Notas no cenário:** pêra e jasmim em todas as cenas de produto — o padrão J'adore.
- **Narração transcrita (confiança alta; logprob −0,18/−0,28; prob. de não-fala 0,21–0,26; confirmada pela legenda — o Whisper ouviu "Amanhã começa agora" por "A manhã começa agora", "Jasmine, rose" por "Jasmim, rosa" e "Sem por cento. Um espreino pulso" por "100%. Um spray no pulso"):**
  - 0,00–4,00 s: "Zero por cento. Acorda! O dia ainda nem começou!"
  - 4,00–8,00 s: "Vinte por cento. Pêra e melão abrem o dia."
  - 8,00–12,00 s: "Quarenta por cento. O frasco na mão. A manhã começa agora."
  - 12,00–17,29 s: "Sessenta por cento. Suave como seda, presente o dia todo."
  - 17,29–23,45 s: "Oitenta por cento. Jasmim, rosa e baunilha. O cheiro que fica."
  - 23,45–26,58 s: "Qual é o último passo da sua manhã?"
  - 26,58–30,58 s: "100%. Um spray no pulso. Pronta para o dia."
- **Texto em tela:** títulos dos cards + legenda queimada (igual à narração).
- **Prompt provável de geração:**
  - *Imagens (a partir da foto real do J'adore No. 007 — Regra nº 0 e nº 1, o padrão de referência):* 7 imagens: (1) capa com frasco + pêra + jasmim sobre pedra bege; (2) card de notas completo; (3) close do gargalo dourado com jasmim; (4) card "O QUE ELA CAUSA"; (5) frasco + pêra + jasmim; (6) card de pergunta; (7) frasco sobre seda bege com preço. Sem texto na imagem gerada.
  - *Vídeo (Veo Fast, 9:16, 30,5 s):* "Sequência 0% → 20% → 40% → 60% → 80% → pergunta → 100%, dissolves suaves, zoom lento nas cenas de produto, luz da manhã; narração feminina em português."
  - *Storyboard (5 beats do BRAND-CONTEXT, expandidos para 7 cards):* acordar (0%) → notas/topo (20%) → frasco na mão (40%) → causa (60%) → fundo (80%) → pergunta → fechamento com preço (100%).
- **Observações QC:** ⚠️ **divergência de preço — o card final do vídeo diz "J'adore · R$75 · 25ml", mas o catálogo e a Regra nº 1 dizem R$70** (ver Divergência 1 no arquivo principal). Todo o resto dentro do padrão; este é o vídeo-padrão do formato Morning Routine.

## R8 — Morning Routine Qaed (versão corrigida)

- **Arquivo:** `~/workspace/qc/reels/morning-routine-qaed-corrigida/reel-morning-routine-qaed-corrigida-c3addc7d.mp4`
- **Duração / dimensões medidas:** 30,95 s · 720x1280 (9:16) · 30 fps · H.264 + AAC 44,1 kHz
- **Produto:** Qaed Al Fursan — árabe, 90 ml (fechamento: "QAED AL FURSAN · R$260 · 90ml"). Skill `reels-narrados`: R$260, 90 ml, versão corrigida — **usar esta**.
- **Descrição visual (frames, 7 beats com progressão em %; paleta escura/dourada, diferente do bege claro dos demais — árabe noturno/luxuoso):**
  1. **0%:** título "QAED AL FURSAN", caixa preta com cavalo dourado + frasco preto e dourado, açafrão e flores ao redor. "0%. O despertador toca. O dia começa agora."
  2. **20%:** card "AS NOTAS — TOPO: Açafrão · Abacaxi; CORAÇÃO: Jasmim · Bálsamo de Abeto; FUNDO: Oud · Cedro · Âmbar; 20%. Açafrão e abacaxi abrem a manhã. Fixação de 6 a 8 horas".
  3. **40%:** frasco sozinho sobre fundo claro com açafrão e abacaxi. "O frasco aberto. O poder já está com você." (slide 3 corrigido, conforme a skill).
  4. **60%:** card "O QUE ELE CAUSA — 60%. O cheiro do poder que chega antes de você."
  5. **80%:** cena escura/dourada, caixa + frasco com açafrão. "Oud, cedro e âmbar — a base que sustenta o dia."
  6. **Pergunta:** card "Qual cheiro abre o seu dia?"
  7. **100%:** frasco sobre seda clara com açafrão, canela e jasmim. "100%. O último spray. O dia é seu." + "QAED AL FURSAN · R$260 · 90ml / Link na bio · Salve este post".
- **Notas no cenário:** açafrão, abacaxi, canela, jasmim.
- **Narração transcrita (confiança alta; logprob −0,26/−0,40; prob. de não-fala 0,00–0,16; confirmada pela legenda — o Whisper ouviu "A safrão" por "Açafrão", "abrem amanhã" por "abrem a manhã" e "Oude" por "Oud"):**
  - 0,00–5,24 s: "0%. O despertador toca. O dia começa agora."
  - 5,24–9,62 s: "20%. Açafrão e abacaxi abrem a manhã."
  - 9,62–14,34 s: "40%. O frasco aberto. O poder já está com você."
  - 14,34–18,94 s: "60%. O cheiro do poder que chega antes de você."
  - 18,94–24,66 s: "80%. Oud, cedro e âmbar. A base que sustenta o dia."
  - 24,66–26,90 s: "Qual cheiro abre o seu dia?"
  - 26,90–30,90 s: "100%. O último spray. O dia é seu."
- **Texto em tela:** títulos dos cards + legenda queimada (igual à narração).
- **Prompt provável de geração:**
  - *Imagens (a partir da foto real do Qaed Al Fursan — Regra nº 0):* 7 imagens no padrão Morning Routine com paleta árabe escura/dourada: (1) capa com caixa do cavalo dourado + frasco; (2) card de notas; (3) frasco aberto com açafrão e abacaxi; (4) card "O QUE ELE CAUSA"; (5) cena escura/dourada com caixa + frasco; (6) card de pergunta; (7) frasco sobre seda com preço. Sem texto na imagem gerada.
  - *Vídeo (Veo Fast, 9:16, 30,9 s):* "Sequência 0% → 20% → 40% → 60% → 80% → pergunta → 100%, dissolves suaves, zoom lento nas cenas de produto, luz quente/dourada; narração feminina em português, tom de poder/confiança."
  - *Storyboard:* despertar (0%) → topo (20%) → frasco aberto (40%) → causa (60%) → base (80%) → pergunta → fechamento com preço (100%).
- **Observações QC:** dentro do padrão; os slides 3 ("40%. O frasco aberto. O poder já está com você.") e 7 ("100%. O último spray. O dia é seu.") conferem com a versão corrigida registrada na skill — **não usar nenhuma versão anterior do Morning Routine Qaed**.

## R9 — Vídeo do corredor da loja

- **Arquivo:** `~/workspace/qc/reels/video-legenda-pedido/video-loja-corredor-perfumes-76d72837.mp4`
- **Duração / dimensões medidas:** 17,83 s · 480x864 (9:16) · 24 fps · H.264 + AAC 44,1 kHz
- **Produto:** nenhum perfume específico — é o corredor da loja. Nenhum preço aparece.
- **Descrição visual (frames):** mulher de camiseta branca larga, calça preta e mochila preta caminhando pelo corredor de uma perfumaria: prateleiras iluminadas dos dois lados, cheias de frascos; luz quente/amarelada, piso de madeira escura. A câmera acompanha: ela caminha de frente, vira de costas, afasta-se pelo corredor, vira-se e volta em direção à câmera tocando uma prateleira. É a mesma protagonista do filme GTA (mesma roupa, mesma mochila, mesmo traço de ilustração). Nenhum frasco legível em destaque; nenhum texto na imagem.
- **Narração:** **não transcrita — o Whisper com VAD não encontrou nenhum segmento de fala (0 segmentos); o áudio contínuo é trilha musical/ambiente.** Não há legenda queimada.
- **Texto em tela:** nenhum. A legenda para este vídeo foi criada à parte em `~/workspace/qc/reels/video-legenda-pedido/legenda.txt` (não faz parte do vídeo).
- **Prompt provável de geração:**
  - *Imagem/vídeo (Veo Fast, 9:16, 17,8 s):* "Mulher de camiseta branca e mochila preta caminhando pelo corredor de uma perfumaria de luxo, prateleiras iluminadas cheias de perfumes dos dois lados, luz quente, piso de madeira; câmera em travelling acompanhando a caminhada, ela se afasta pelo corredor e volta em direção à câmera; estilo cinematográfico realista, sem texto na imagem, sem narração — só trilha."
- **Observações QC:** ⚠️ **este vídeo é a mesma sequência de planos do clipe F6 (06·W04 Prateleiras) do filme GTA** — mesmos enquadramentos, mesma ordem, durações praticamente iguais (17,83 s aqui contra 17,86 s lá; comparação de pixels do frame de t=5 s: diferença média de 10,5/255, compatível com re-encode + mudança de resolução). A diferença é a exportação: aqui 480x864 sem nenhuma tag de metadado; lá 720x1280, também sem tags. Ou seja: não é uma gravação independente — é um re-export do W04. Ver Divergência 2 no arquivo principal.
