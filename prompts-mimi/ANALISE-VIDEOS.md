# Análise dos vídeos — MAISON de MiMi (@maison.demimi)

> **Objetivo:** extrair, de cada vídeo aprovado da loja, o prompt provável de geração (imagem + vídeo), para reutilizar o padrão na criação de novos vídeos.
> **Data da análise:** 2026-11-30 (medições feitas em 2026-12-01, fuso -03).
> **Fundação lida antes da análise:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md`, `~/workspace/qc/REGRAS.md`, `~/workspace/custom-skills/reels-narrados/SKILL.md`, `~/workspace/custom-skills/gta-cinematico/SKILL.md`, `/opt/muse/skills/transcribe-recordings/SKILL.md`.
> **Regras nº 0–3 do QC valem por cima de tudo** e são repetidas no cabeçalho de cada prompt reconstruído: (0) toda imagem deriva SEMPRE da foto real do produto anexada — nunca gerar frasco aleatório nem alterar frasco/rótulo/cor/formato; sem foto modelo, parar e avisar; nunca escrever texto na imagem gerada; (1) padrão J'adore; (2) nunca colar a foto num fundo — o perfume nasce integrado à cena; (3) metadados da MiMi, nunca metadados de IA.

## 1. O que é

Análise dos 21 vídeos do QC (9 reels narrados + 4 clipes GTA + 8 do filme GTA): descrição visual por frames, narração transcrita e prompt provável de geração de cada um, divergências encontradas e os 4 moldes de reutilização (ao fim do arquivo).

## 2. Quando usar

- Reutilizar o padrão de um vídeo aprovado do QC para criar um vídeo novo (moldes 1–4).
- Conferir narração, duração, formato ou metadados de um vídeo do QC antes de republicar ou referenciar.
- Conferir a atribuição de cena dos 4 clipes GTA (C01–C04, por conteúdo) ou as divergências registradas.

## 3. Como usar

Ler o Método abaixo (medições com `ffprobe`/`ffmpeg`, transcrição com faster-whisper cruzada com a legenda queimada), depois a Parte do vídeo (A reels, B clipes GTA, C filme GTA) e, para criar um vídeo novo, os moldes em "Padrões extraídos".

## 4. Regras do QC que se aplicam

- **Regras nº 0–4 do QC** — ver o texto integral em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc` (`~/workspace/qc/REGRAS.md`): nº 0 imagem modelo; nº 1 padrão J'adore; nº 2 nunca colagem; nº 3 metadados da MiMi (9 dos 12 vídeos GTA trazem `encoder: Google` — substituir antes de republicar); nº 4 movimento em vídeo (a imagem não se movimenta — nada de pan lateral, vai-e-vem, tremor, passo marcado ou slide-in; exceção: o Ken Burns com easing aprovado no reel v2).
- **Os prompts reconstruídos descrevem o que foi medido nos vídeos recebidos; não são opções para vídeos novos.** Os movimentos de câmera citados nas Partes A–C (zoom, pan, órbita, tracking) são medições do que já existe no disco. Para vídeos novos vale a Regra nº 4, salvo o Ken Burns com easing aprovado no reel v2.

## 5. O que NÃO fazer

- Tratar os prompts reconstruídos como os prompts originais dos vídeos.
- Usar como opção para vídeos novos os movimentos descritos nas medições — para vídeos novos vale a Regra nº 4, salvo o Ken Burns com easing aprovado no reel v2.
- Reutilizar o card final do Morning Routine J'adore com "R$75" sem confirmar com o Elton — o catálogo e a Regra nº 1 dizem R$70 (Divergência 1).
- Completar por invenção as cenas/batidas que não chegaram (C05–C08, batidas 5–17).
- Usar como narração confirmada os 2 segmentos transcritos com ressalva (Bareeq "E o dia todo seu." e Coco "Qual é o seu toque final?") sem rever o trecho do vídeo.

## Método

- **21 vídeos verificados no disco** — 9 em `~/workspace/qc/reels/` e 12 em `~/workspace/qc/videos/`. Nenhum vídeo a mais ou a menos que a lista da tarefa.
- **Duração e dimensões medidas com `ffprobe`** (não copiadas das skills): todos são MP4 H.264; os reels têm AAC 44,1 kHz estéreo, os GTA têm AAC 48 kHz estéreo — exceto o Good Girl, que **não tem faixa de áudio**.
- **Frames extraídos com `ffmpeg` para `/tmp`** (nunca para o QC): 5 frames por vídeo + amostragem densa (1 fps) nos reels curtos e 1 frame/3 s nos reels longos. A descrição visual abaixo é o que foi **visto nos frames**, não inferido dos nomes dos arquivos.
- **Transcrição com faster-whisper (modelo `small`, CPU, int8, VAD, idioma `pt`)**, seguindo a skill de transcrição (áudio decodificado com ffmpeg; o helper `transcribe_chunks.py` não pôde ser usado porque não há modelo local instalado nem `faster-whisper` no Python do sistema — instalado um venv temporário só para esta análise e removido depois). Cada transcrição foi **cruzada com a legenda queimada no vídeo**: onde o Whisper errou uma palavra por causa da trilha musical (ex.: "Amanhã" em vez de "A manhã"), a legenda visível no frame confirma a correção — esses casos estão marcados. **Nenhuma narração foi inventada.**
- **Atribuição de cena dos 4 clipes GTA feita só depois de conferir o conteúdo** de cada vídeo (ver Parte B).
- **Legendas queimadas:** todos os 9 reels têm legenda queimada em branco com contorno preto na parte inferior. Nenhum vídeo GTA tem legenda.

## Resultado em números

| | Quantidade |
|---|---|
| Vídeos analisados | **21** (9 reels + 4 clipes GTA + 8 do filme GTA) |
| Narração transcrita com confiança | **7** (Euphoria, Flower, 212 VIP Rosé, Bareeq Al Dahab, Morning Routine J'adore, Morning Routine Qaed corrigida, Virada de Natal Coco) |
| Sem transcrição | **14** — 1 sem faixa de áudio (Good Girl, só legenda) + 13 com trilha musical/ambiente sem fala (vídeo do corredor + 12 GTA) |
| Duração total medida | reels 167,0 s · GTA 117,1 s · **total 284,1 s** |

## Resumo — todos os vídeos

| # | Vídeo | Duração medida | Dimensões | fps | Áudio | Narração |
|---|---|---|---|---|---|---|
| R1 | Euphoria | 7,58 s | 720x1280 (9:16) | 24 | AAC | transcrita ✓ |
| R2 | Flower by Kenzo | 10,79 s | 720x1280 (9:16) | 24 | AAC | transcrita ✓ |
| R3 | 212 VIP Rosé | 10,24 s | 720x1280 (9:16) | 24 | AAC | transcrita ✓ |
| R4 | Good Girl | 10,00 s | 720x1280 (9:16) | 24 | **sem faixa de áudio** | não transcrita — só legenda |
| R5 | Bareeq Al Dahab | 24,80 s | 720x1280 (9:16) | 30 | AAC | transcrita ✓ |
| R6 | Virada de Natal Coco | 24,32 s | 720x1280 (9:16) | 30 | AAC | transcrita ✓ |
| R7 | Morning Routine J'adore | 30,52 s | 720x1280 (9:16) | 30 | AAC | transcrita ✓ |
| R8 | Morning Routine Qaed (corrigida) | 30,95 s | 720x1280 (9:16) | 30 | AAC | transcrita ✓ |
| R9 | Vídeo do corredor da loja | 17,83 s | 480x864 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| G1 | Clipe 01 | 7,93 s | 1280x720 (16:9) | 24 | AAC | não transcrita — música, sem fala |
| G2 | Clipe 02 | 7,93 s | 1280x720 (16:9) | 24 | AAC | não transcrita — música, sem fala |
| G3 | Clipe 03 | 7,93 s | 1280x720 (16:9) | 24 | AAC | não transcrita — música, sem fala |
| G4 | Clipe 04 | 7,93 s | 1280x720 (16:9) | 24 | AAC | não transcrita — música, sem fala |
| F1 | 01·C01 A cidade | 7,93 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F2 | 02·W01 A chegada | 7,93 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F3 | 03·C02 A protagonista | 10,03 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F4 | 04·W02 O olhar | 17,86 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F5 | 05·W03 Entrando | 7,93 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F6 | 06·W04 Prateleiras | 17,86 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F7 | 07·C04 Hypnotic Poison 027 | 7,93 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |
| F8 | 08·W05 Com o 027 | 7,93 s | 720x1280 (9:16) | 24 | AAC | não transcrita — música, sem fala |

**Metadados dos arquivos (ffprobe, tags do container):** os 8 reels com narração/legenda trazem metadados da MiMi — `title=MAISON de MiMi`, `artist=Maison de MiMi`, `copyright=© Maison de MiMi`, `comment=Maison de MiMi — perfumes árabes e importados | fabiana.eu.org`, `encoder=Lavf62.12.102` (Regra nº 3 atendida). O vídeo do corredor **não tem nenhuma tag**. Nos 12 GTA, 9 trazem `encoder=Google` (os 4 clipes + F1, F2, F5, F7, F8) e 3 não trazem tag alguma (F3, F4, F6) — nenhum traz metadados da MiMi (ver Divergências, item 5). Datas de criação (tags): Euphoria 2026-11-17 23:08 UTC; J'adore 2026-11-18 01:08 UTC; Qaed 2026-11-18 01:41 UTC; Flower 2026-11-18 12:10 UTC; Coco 2026-11-18 12:19 UTC; Bareeq 2026-11-18 16:28 UTC; 212 VIP Rosé 2026-11-18 19:16 UTC; Good Girl 2026-11-19 13:07 UTC.

---

# PARTE A — Reels narrados (9 vídeos)

Dois formatos distintos foram encontrados nos reels, e o prompt provável muda entre eles:

- **Formato A — "Hero animada" (R1–R4):** UMA única imagem hero animada com zoom suave com easing (efeito Ken Burns, formato aprovado no reel v2) + narração em 2 falas. Duração 7,6–10,8 s. (O pan lento medido em alguns vídeos recebidos é registro do que já existe — não é opção para vídeos novos; ver §4.)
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
- **Observações QC:** ⚠️ **divergência de preço — o card final do vídeo diz "J'adore · R$75 · 25ml", mas o catálogo e a Regra nº 1 dizem R$70** (ver Divergências, item 1). Todo o resto dentro do padrão; este é o vídeo-padrão do formato Morning Routine.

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
- **Observações QC:** ⚠️ **este vídeo é a mesma sequência de planos do clipe F6 (06·W04 Prateleiras) do filme GTA** — mesmos enquadramentos, mesma ordem, durações praticamente iguais (17,83 s aqui contra 17,86 s lá; comparação de pixels do frame de t=5 s: diferença média de 10,5/255, compatível com re-encode + mudança de resolução). A diferença é a exportação: aqui 480x864 sem nenhuma tag de metadado; lá 720x1280, também sem tags. Ou seja: não é uma gravação independente — é um re-export do W04. Ver Divergências, item 2.

---

# PARTE B — Clipes GTA, cenas 1–8 (4 vídeos, 16:9)

Prometidos 8 clipes, recebidos 4, sem identificação de cena nos nomes dos arquivos. **A atribuição abaixo foi feita conferindo o conteúdo de cada vídeo** — e, verificado o conteúdo, os 4 correspondem às cenas C01–C04, **nesta ordem**. Cenas C05–C08 (Good Girl, VIP Rosé, Classique/La Nuit, coleção) **não chegaram** — não inventar.

Todos os 4: 7,93 s · 1280x720 (16:9 horizontal) · 24 fps · H.264 + AAC 48 kHz · `encoder=Google` · sem metadados da MiMi. Áudio contínuo sem silêncios; o Whisper com VAD não encontrou fala em nenhum (0 segmentos) — **trilha musical, sem narração e sem legenda**.

## G1 — Clipe 01 → Cena C01, A cidade

- **Arquivo:** `~/workspace/qc/videos/gta-clipes-cenas-1-8/clipe-01-341d622c.mp4`
- **Duração / dimensões medidas:** 7,93 s · 1280x720 (16:9) · 24 fps
- **Descrição visual (frames):** outdoor luminoso "MAISON DE MIMI" com o logotipo do frasco e flor, em rosa/laranja neon, contra o céu roxo-rosado de Vice City ao entardecer; palmeiras e prédios ao fundo. Câmera: pan lento para a direita ao longo do outdoor, com leve mudança de luz (o neon vai de rosa a laranja). Estilo GTA/Vice City: cores saturadas, contorno de ilustração, céu magenta.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Outdoor neon 'MAISON DE MIMI' com logotipo de frasco de perfume e flor, em cidade estilo GTA Vice City ao entardecer, céu roxo e rosa, palmeiras, prédios com luzes, estilo de ilustração de videogame, cores saturadas, sem texto além do letreiro."
  - *Vídeo (Veo Fast, 16:9, 7,9 s):* "Pan lento para a direita ao longo do outdoor, luz neon pulsando suavemente de rosa para laranja; sem cortes, sem narração — só trilha."

## G2 — Clipe 02 → Cena C02, A protagonista

- **Arquivo:** `~/workspace/qc/videos/gta-clipes-cenas-1-8/clipe-02-29deb968.mp4`
- **Duração / dimensões medidas:** 7,93 s · 1280x720 (16:9) · 24 fps
- **Descrição visual (frames):** close da protagonista — mulher de cabelos pretos lisos até os ombros, camiseta branca larga, mochila preta — em rua neon à noite, bokeh rosa/roxo de letreiros e carros ao fundo. Câmera: push-in lento do plano médio ao close do rosto; ela olha para a câmera e entreabre os lábios no final. Traço de ilustração estilo GTA, pele suave, luz rosa no rosto.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Retrato estilo GTA de mulher de cabelos pretos e camiseta branca com mochila, em rua de Vice City à noite, letreiros neon rosa e roxo desfocados ao fundo, luz rosa no rosto, ilustração de videogame."
  - *Vídeo (Veo Fast, 16:9, 7,9 s):* "Push-in lento do plano médio até o close do rosto; ela vira o olhar para a câmera no final; sem cortes, sem narração — só trilha."

## G3 — Clipe 03 → Cena C03, A experiência (interior da loja)

- **Arquivo:** `~/workspace/qc/videos/gta-clipes-cenas-1-8/clipe-03-a3a108a7.mp4`
- **Duração / dimensões medidas:** 7,93 s · 1280x720 (16:9) · 24 fps
- **Descrição visual (frames):** interior da loja MAISON de MiMi: parede central com o logotipo do frasco e flor iluminado e "MAISON DE MIMI" abaixo; prateleiras dos dois lados cheias de frascos; mesa central com perfumes em destaque. Luz quente dourada. Câmera: travelling/dolly lento para a frente e para a direita, revelando mais prateleiras e a mesa de produtos. Nenhum frasco específico legível; nenhum personagem.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Interior de perfumaria de luxo, parede com logotipo iluminado de frasco de perfume e flor e o nome 'MAISON DE MIMI', prateleiras cheias de frascos dos dois lados, mesa central com perfumes, luz quente dourada, estilo GTA/Vice City, sem texto além do logotipo."
  - *Vídeo (Veo Fast, 16:9, 7,9 s):* "Dolly lento para a frente pelo interior da loja, revelando as prateleiras e a mesa de produtos; sem cortes, sem narração — só trilha."

## G4 — Clipe 04 → Cena C04, Hypnotic Poison 027

- **Arquivo:** `~/workspace/qc/videos/gta-clipes-cenas-1-8/clipe-04-6139e66f.mp4`
- **Duração / dimensões medidas:** 7,93 s · 1280x720 (16:9) · 24 fps
- **Descrição visual (frames):** close do frasco vermelho escuro "HYPNOTIC POISON 027" em formato de maçã, tampa dourada, com uma maçã vermelha à esquerda; fundo escuro com bokeh dourado e vermelho; brilho/sparkle atravessando o vidro no meio do clipe. Câmera: zoom-in lento no frasco. Cores: vermelho profundo, dourado, preto.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do Hypnotic Poison Apple No. 027 — Regra nº 0):* "Close do frasco vermelho em formato de maçã 'HYPNOTIC POISON 027' com tampa dourada, maçã vermelha ao lado, fundo escuro com bokeh dourado e vermelho, luz quente, frasco integrado à cena, sem texto adicionado."
  - *Vídeo (Veo Fast, 16:9, 7,9 s):* "Zoom-in lento no frasco com um brilho suave atravessando o vidro; sem cortes, sem narração — só trilha."
  - *Storyboard:* a cena do primeiro perfume da noite ("O VENENO QUE VICIA", conforme o storyboard da cena 4).

---

# PARTE C — Filme GTA, batidas 1–4 (8 vídeos, 9:16)

Ordem das 10 batidas conforme a skill `gta-cinematico`; recebidas as batidas 1–4 (clipes 01–08). **Batidas 5–17 (clipes 09–17) não chegaram — lacuna, não completar por invenção.** Todos: 720x1280 (9:16) · 24 fps · H.264 + AAC 48 kHz. Áudio contínuo; o Whisper com VAD não encontrou fala em nenhum (0 segmentos) — **trilha musical, sem narração e sem legenda**. Metadados: F1, F2, F5, F7, F8 trazem `encoder=Google`; F3, F4, F6 não trazem tag alguma; nenhum traz metadados da MiMi.

## F1 — 01·C01 A cidade (batida 1)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-1-2/01-c01-a-cidade-16c0a55e.mp4`
- **Duração / dimensões medidas:** 7,93 s · 720x1280 (9:16) · 24 fps · `encoder=Google`
- **Descrição visual (frames):** plano aberto da rua em Vice City à noite: a loja MAISON de MiMi com letreiro rosa neon e vitrine iluminada, prédios ao fundo, céu roxo; um carro esportivo roxo atravessa a rua da esquerda para a direita e segue em frente; pedestres na calçada. Câmera: pan/tracking lento acompanhando o carro. É a versão vertical e mais aberta da mesma cena do clipe G1 (o outdoor aqui aparece como fachada da loja, não como close).
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Rua de Vice City à noite, loja de perfumes 'MAISON DE MIMI' com letreiro neon rosa e vitrine iluminada, carro esportivo roxo na rua molhada refletindo o neon, prédios e céu roxo ao fundo, estilo GTA, sem texto além do letreiro."
  - *Vídeo (Veo Fast, 9:16, 7,9 s):* "Tracking lento acompanhando o carro esportivo roxo que atravessa a rua em frente à loja; reflexos do neon no asfalto molhado; sem cortes, sem narração — só trilha."

## F2 — 02·W01 A chegada (batida 1)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-1-2/02-w01-a-chegada-9315b6a8.mp4`
- **Duração / dimensões medidas:** 7,93 s · 720x1280 (9:16) · 24 fps · `encoder=Google`
- **Descrição visual (frames):** a protagonista (camiseta branca, calça preta, mochila preta) caminhando em direção à câmera pelo meio da rua neon à noite; letreiros rosa ("BLOW SALE", "HOTEL") e carros dos dois lados; asfalto molhado refletindo o neon. Câmera: push-in lento — ela vai do plano médio ao plano mais fechado. Ela olha para a câmera o tempo todo.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Mulher de camiseta branca e mochila preta caminhando em direção à câmera no meio de rua neon de Vice City à noite, letreiros rosa, carros estacionados, asfalto molhado com reflexos, estilo GTA, sem texto além dos letreiros da rua."
  - *Vídeo (Veo Fast, 9:16, 7,9 s):* "Push-in lento enquanto ela caminha em direção à câmera; sem cortes, sem narração — só trilha."

## F3 — 03·C02 A protagonista (batida 2)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-1-2/03-c02-a-protagonista-ea4ea02e.mp4`
- **Duração / dimensões medidas:** 10,03 s · 720x1280 (9:16) · 24 fps · sem tags de metadado
- **Descrição visual (frames):** a protagonista de perfil na rua neon, virando o rosto para a câmera em câmera lenta; push-in contínuo do plano médio ao close do rosto; ela sorri levemente no final. Fundo: carros (um amarelo), letreiros rosa e amarelo desfocados. É a versão vertical e mais longa da cena do clipe G2 (7,93 s → 10,03 s).
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Mulher de cabelos pretos e camiseta branca em rua neon de Vice City à noite, virando o rosto para a câmera, carros e letreiros desfocados ao fundo, estilo GTA."
  - *Vídeo (Veo Fast, 9:16, 10,0 s):* "Ela vira o rosto para a câmera em câmera lenta enquanto a câmera faz push-in até o close; sorriso leve no final; sem cortes, sem narração — só trilha."

## F4 — 04·W02 O olhar (batida 2)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-1-2/04-w02-o-olhar-e2060729.mp4`
- **Duração / dimensões medidas:** 17,86 s · 720x1280 (9:16) · 24 fps · sem tags de metadado
- **Descrição visual (frames):** a protagonista caminhando de costas pelo meio da rua neon, afastando-se da câmera; ela olha por cima do ombro para trás duas vezes (no início e no meio do clipe) e segue andando. Rua com carros dos dois lados (azul, vermelho, rosa), letreiros neon, asfalto molhado, céu azul-escuro. Câmera: travelling por trás, acompanhando a caminhada, com leve aproximação. É o clipe mais longo da batida 2.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Mulher de camiseta branca e mochila preta caminhando de costas pelo meio de rua neon de Vice City à noite, olhando por cima do ombro, carros e letreiros dos dois lados, asfalto molhado, estilo GTA."
  - *Vídeo (Veo Fast, 9:16, 17,9 s):* "Travelling por trás acompanhando a caminhada; ela olha para trás por cima do ombro duas vezes e continua andando; sem cortes, sem narração — só trilha."

## F5 — 05·W03 Entrando (batida 3)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-3-4/05-w03-entrando-a0c64ed4.mp4`
- **Duração / dimensões medidas:** 7,93 s · 720x1280 (9:16) · 24 fps · `encoder=Google`
- **Descrição visual (frames):** a protagonista na porta de vidro da loja ("MAISON de MiMi" no letreiro), entrando: ela atravessa a porta (efeito de dissolve da rua para o interior), caminha pelo interior iluminado em direção à câmera, entre prateleiras; no final, plano mais fechado dela andando. Luz quente interna. ⚠️ **A tatuagem no antebraço esquerdo dela aparece nos frames finais** — a skill registra que "a regeneração dele sem tatuagem depende do código do Google"; nesta versão recebida a tatuagem continua visível.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem:* "Mulher de camiseta branca entrando pela porta de vidro de uma perfumaria 'MAISON de MiMi' à noite, interior quente e iluminado com prateleiras de perfumes, estilo GTA."
  - *Vídeo (Veo Fast, 9:16, 7,9 s):* "Ela atravessa a porta de vidro com dissolve da rua para o interior e caminha em direção à câmera entre as prateleiras; sem cortes bruscos, sem narração — só trilha."
- **Observações:** ver Divergências, item 4 (tatuagem).

## F6 — 06·W04 Prateleiras (batida 3)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-3-4/06-w04-prateleiras-08913b95.mp4`
- **Duração / dimensões medidas:** 17,86 s · 720x1280 (9:16) · 24 fps · sem tags de metadado
- **Descrição visual (frames):** idêntica à do vídeo do corredor R9: a protagonista caminhando pelo corredor da loja entre prateleiras iluminadas cheias de frascos, de frente, de costas (mochila preta visível), afastando-se e voltando em direção à câmera, tocando uma prateleira. Luz quente, piso de madeira escura.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:** o mesmo do R9 — "travelling acompanhando a caminhada dela pelo corredor da perfumaria, entre prateleiras iluminadas; ela se afasta e volta em direção à câmera; sem narração — só trilha."
- **Observações:** ver R9 e Divergências, item 2 — é a mesma sequência do vídeo do corredor, em exportação diferente (720x1280 aqui, 480x864 lá).

## F7 — 07·C04 Hypnotic Poison 027 (batida 4)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-3-4/07-c04-hypnotic-poison-0db905cb.mp4`
- **Duração / dimensões medidas:** 7,93 s · 720x1280 (9:16) · 24 fps · `encoder=Google`
- **Descrição visual (frames):** close do frasco vermelho em formato de maçã "HYPNOTIC POISON 027" com tampa dourada e spray, maçã vermelha à esquerda, fundo preto com bokeh dourado e vermelho; texto em serifada dourada no canto inferior esquerdo: "HYPNOTIC POISON — O VENENO QUE VICIA." (só nos 2 primeiros segundos, depois some). Câmera: zoom-in lento no frasco. É a versão vertical da cena do clipe G4, com o texto da cena 4 do storyboard.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do Hypnotic Poison Apple No. 027 — Regra nº 0):* "Close do frasco vermelho em formato de maçã 'HYPNOTIC POISON 027' com tampa dourada, maçã vermelha ao lado, fundo preto com bokeh dourado, frasco integrado à cena, sem texto na imagem gerada (o texto 'O VENENO QUE VICIA' é composto depois, no builder)."
  - *Vídeo (Veo Fast, 9:16, 7,9 s):* "Zoom-in lento no frasco com brilho suave no vidro; sem cortes, sem narração — só trilha."
- **Observações:** o texto que aparece no vídeo é o texto da cena 4 do storyboard — coerente com a skill; na geração, o texto não vai na imagem (Regra nº 0), é composto depois.

## F8 — 08·W05 Com o 027 (batida 4)

- **Arquivo:** `~/workspace/qc/videos/gta-filme-batidas-3-4/08-w05-com-o-027-8629fd70.mp4`
- **Duração / dimensões medidas:** 7,93 s · 720x1280 (9:16) · 24 fps · `encoder=Google`
- **Descrição visual (frames):** a protagonista caminhando em direção à câmera pelo corredor da loja, segurando o frasco vermelho do 027 na mão direita; ao fundo, na parede, um quadro/poster de maçãs vermelhas; prateleiras iluminadas dos dois lados. Câmera: push-in lento / travelling reverso acompanhando a aproximação dela. ⚠️ A tatuagem no antebraço esquerdo aparece nos frames finais.
- **Narração:** não transcrita — música, sem fala.
- **Prompt provável de geração:**
  - *Imagem (a partir da foto real do Hypnotic Poison Apple No. 027 — Regra nº 0):* "Mulher de camiseta branca caminhando em direção à câmera pelo corredor de uma perfumaria, segurando o frasco vermelho em formato de maçã na mão, poster de maçãs vermelhas na parede ao fundo, prateleiras iluminadas, luz quente, estilo GTA."
  - *Vídeo (Veo Fast, 9:16, 7,9 s):* "Travelling reverso acompanhando a aproximação dela com o frasco na mão; sem cortes, sem narração — só trilha."
- **Observações:** ver Divergências, item 4 (tatuagem).

---

# Divergências encontradas (vídeos × skills reels-narrados / gta-cinematico)

## 1. Preço do J'adore no vídeo ≠ catálogo — CONFIRMAR COM O ELTON
O card final do Morning Routine J'adore (R7) diz **"J'adore · R$75 · 25ml"**. O catálogo (`catalogo-perfumes/CATALOGO.md`, #007 I Love J'adore) e a Regra nº 1 do QC dizem **R$70**. A skill `reels-narrados` também registra o padrão J'adore como "R$70". Os demais preços conferem: Qaed R$260/90 ml (R8) ✓; 212 VIP Rosé R$75 e Good Girl Stiletto R$85 na lista "OS 5 DA NOITE" do GTA ✓ (catálogo #034 R$75 e #126 R$85); Hypnotic Poison 027 R$75 ✓ (catálogo #027). **Não reutilizar o card de R$75 do J'adore sem confirmar.**

## 2. O vídeo do corredor (R9) é o mesmo clipe do W04 (F6) — não são dois vídeos
Mesma sequência de planos, mesma ordem, durações 17,83 s (R9) vs 17,86 s (F6), mesmo áudio (média −16,3 dB vs −16,2 dB, pico −0,2 dB nos dois; nenhum dos dois tem fala) e frames correspondentes (diferença média de pixels de 10,5/255 no frame de t=5 s, compatível com re-encode + redução de resolução). Diferenças: R9 é 480x864 sem nenhuma tag de metadado; F6 é 720x1280, também sem tags. A skill `reels-narrados` trata o corredor como um vídeo próprio ("exceto o vídeo do corredor da loja, que é 480x864") — correto quanto ao formato, mas **a origem é o clipe W04 do filme GTA**. A legenda criada em `reels/video-legenda-pedido/legenda.txt` continua válida para qualquer um dos dois arquivos.

## 3. Clipes GTA 01–04: cena atribuída por conteúdo (não por nome de arquivo) — CONFIRMADO
Os nomes dos arquivos (`clipe-01` a `clipe-04`) não identificam a cena, como a skill já alertava. Conferido o conteúdo: **01 = C01 A cidade, 02 = C02 A protagonista, 03 = C03 A experiência, 04 = C04 Hypnotic Poison 027 — nesta ordem**. A atribuição pode ser reutilizada. Cenas C05–C08 continuam sem chegar (lacuna mantida).

## 4. Tatuagem da protagonista continua visível em W03 e W05
A skill `gta-cinematico` registra: "O W03 é a versão atual; a regeneração dele sem tatuagem depende do código do Google." No W03 recebido (F5), a tatuagem no antebraço esquerdo aparece nos frames finais; no W05 (F8), também aparece nos frames finais. Não há versão sem tatuagem no disco. Não regenerar sem pedir ao Elton.

## 5. Metadados dos vídeos GTA — Regra nº 3 não atendida
Nenhum dos 12 vídeos GTA traz metadados da MiMi. 9 trazem `encoder=Google` (G1–G4, F1, F2, F5, F7, F8) e 3 não trazem tag alguma (F3, F4, F6). A skill já alertava para o `encoder: Google` em "um dos clipes" — na medição, são **9 de 12**. Antes de qualquer republicação, substituir pelos metadados da MiMi (título/artista/copyright "Maison de MiMi"). O vídeo do corredor (R9) também não tem tags. Os 8 reels com narração/legenda já trazem os metadados da MiMi.

## 6. Durações e formatos conferem com as skills (sem divergência)
- Reels: 7,58–30,95 s medidos vs "de 7,6 s a 30,9 s" na skill ✓; todos 720x1280, exceto o corredor 480x864 ✓.
- Clipes GTA: 7,93 s cada, 1280x720 ✓ ("7,93 s cada", "são horizontais, não 9:16").
- Filme GTA: 01/02/05/07/08 com 7,93 s; 03 com 10,03 s; 04 e 06 com 17,86 s ✓ — exatamente os valores da skill.
- Morning Routine Qaed: slides 3 ("40%. O frasco aberto. O poder já está com você.") e 7 ("100%. O último spray. O dia é seu.") conferem com a versão corrigida ✓.
- Good Girl: confirmado sem faixa de áudio e sem preço no vídeo; o ml só aparece impresso na caixa (25 ml) ✓ com a lacuna registrada na skill.
- Coco: o vídeo não fecha com card de preço — coerente com o produto estar esgotado no catálogo (#021, R$80, esgotado); não é erro, é o comportamento esperado para produto sem estoque.

## 7. Dois segmentos transcritos com ressalva (não são divergência das skills — são limite da evidência)
- Bareeq (R5), 22,76–24,64 s: "E o dia todo seu." — sem correspondência visível na legenda nos frames amostrados; pode ser frase final sem legenda ou artefato do Whisper sobre a trilha. Não usar como narração confirmada.
- Coco (R6), 19,68–21,12 s: "Qual é o seu toque final?" — narração com confiança alta, mas nenhum card de pergunta foi capturado nos frames amostrados entre 80% e 100%; provavelmente um card rápido entre as duas cenas.

---

# Padrões extraídos — prompts-modelo para reutilizar

Estes são os moldes que se repetem nos 21 vídeos. Cada novo vídeo deve partir de um deles, trocando só produto, notas, preço e ocasião — sempre com a foto real do produto como base (Regra nº 0), Veo Fast por padrão, e storyboard em 5 beats antes de gerar.

## Molde 1 — Hero animada (R1–R4; 7,6–10,8 s; 9:16)
1. **Imagem:** foto real do produto + caixa, sobre pedra/mármore bege ou branco, fundo bege claro, luz suave da manhã, 1–2 elementos das notas no cenário (pétala, taça, baunilha), sem texto na imagem.
2. **Vídeo:** uma única cena; zoom suave com easing (Ken Burns, formato aprovado no reel v2) ou cena estática; sem pan lateral, sem vai-e-vem, sem tremor; sem cortes; 2 falas de narração. (A órbita de 360° do Good Girl e o pan medido no 212 VIP Rosé são o que foi visto nos vídeos recebidos — não são opções para vídeos novos.)
3. **Narração (2 falas):** fala 1 = sensação/notas ("o cheiro que..."); fala 2 = pergunta de engajamento ("...é o seu estilo ou você prefere...?").
4. **Legenda queimada** com o mesmo texto da narração.

## Molde 2 — Morning Routine / beats (R5–R8; 24,3–30,9 s; 9:16)
1. **Imagens:** 6–7 cards no padrão J'adore: (1) capa com título + frasco + notas; (2) card "AS NOTAS" (topo/coração/fundo + fixação); (3) detalhe/close do frasco; (4) card "O QUE ELE/ELA CAUSA"; (5) frasco em plano aberto; (6) card de pergunta; (7) fechamento com preço + "Link na bio · Salve este post". Nos Morning Routines, cada card leva a porcentagem (0% → 20% → 40% → 60% → 80% → 100%).
2. **Vídeo:** dissolves suaves entre cards, zoom suave com easing (Ken Burns, formato aprovado no reel v2) nas cenas de produto; narração feminina em português, uma fala por card.
3. **Narração:** seguir a progressão — acordar → notas do topo → frasco na mão → causa → notas de fundo → pergunta → fechamento com preço.
4. **Variação árabe (Qaed, Bareeq):** mesma estrutura, paleta escura/dourada e luz quente em vez de bege claro; tom de poder/luxo.

## Molde 3 — GTA cinematográfico (G1–G4, F1–F8; 7,9–17,9 s)
1. **Imagens:** cenas estilo GTA/Vice City — cidade neon ao entardecer (roxo/rosa), protagonista de camiseta branca e mochila, interior da loja com logotipo iluminado, close do frasco da cena com o elemento da nota (maçã vermelha no 027). Frasco sempre a partir da foto real do produto (Regra nº 0).
2. **Vídeo:** clipes de 7,93 s (cenas) ou 10,03–17,86 s (caminhadas); um único movimento de câmera por clipe — nos clipes recebidos: pan, push-in, travelling por trás ou dolly (ver Partes B e C); para clipes novos, usar só push-in lento, travelling ou dolly — sem pan lateral, sem vai-e-vem, sem tremor; sem cortes internos; **sem narração, só trilha musical**.
3. **Estrutura do filme:** batidas alternadas C (cena) e W (caminhada): C01 cidade → W01 chegada → C02 protagonista → W02 o olhar → W03 entrando → W04 prateleiras → C04 perfume → W05 com o perfume → (batidas 5–17 não recebidas).
4. **Texto:** nunca na imagem gerada; o texto da cena ("HYPNOTIC POISON — O VENENO QUE VICIA.") é composto depois, no builder.
5. **Formatos:** clipes de cena 16:9 horizontal (1280x720); filme 9:16 vertical (720x1280). Não cortar um para o outro sem aprovação do Elton.

## Molde 4 — Corredor da loja (R9/F6; 17,8 s; 9:16)
1. **Vídeo:** travelling acompanhando a protagonista pelo corredor da loja entre prateleiras iluminadas; ela se afasta e volta em direção à câmera; sem narração, só trilha; sem texto na imagem.
2. **Uso:** serve como "collection tour" (o formato que mais viralizou em 2026 segundo a skill) e como clipe W04 do filme GTA — é o mesmo material, não dois vídeos.

---

# Notas de método e limites

- A transcrição usou faster-whisper `small` (int8, CPU, VAD, `language=pt`). Confiança por vídeo (logprob médio dos segmentos; quanto mais perto de 0, melhor): Euphoria −0,30; Flower −0,28; 212 VIP Rosé −0,32; Bareeq −0,41; J'adore −0,18/−0,28; Qaed −0,26/−0,40; Coco −0,28. Probabilidade de idioma pt = 1,00 em todos. Nos 13 vídeos com áudio mas sem fala, o VAD não encontrou nenhum segmento de voz — coerente com o áudio contínuo sem silêncios medido por `silencedetect` (0 pausas) e com a ausência de legendas nesses vídeos.
- Os textos de narração apresentados são a transcrição **corrigida pela legenda queimada visível nos frames** nos pontos em que o Whisper trocou palavras por causa da trilha (listados em cada bloco). Nenhuma frase foi escrita sem apoio em áudio transcrito ou legenda visível.
- Os prompts reconstruídos são **prováveis**, não os prompts originais (que não vieram com os vídeos): descrevem o que foi visto e medido, no padrão MiMi, para que um novo vídeo equivalente possa ser gerado. Onde o vídeo mostra texto na tela (cards de notas/causa, preço), o prompt indica que o texto é composto depois, no builder — conforme a Regra nº 0.
- Arquivos de trabalho (frames e áudios extraídos, transcrições JSON) ficaram em `/tmp/mimi-frames/`, `/tmp/mimi-audio/` e `/tmp/mimi-transcripts/` — temporários, não fazem parte desta entrega. O venv de transcrição foi removido após o uso. Nenhum outro arquivo do workspace foi editado; nenhuma imagem ou vídeo novo foi gerado.
