# Análise dos vídeos — MAISON de MiMi (@maison.demimi)

> **Objetivo:** extrair, de cada vídeo aprovado da loja, o prompt provável de geração (imagem + vídeo), para reutilizar o padrão na criação de novos vídeos.
> **Data da análise:** 2026-11-30 (medições em 2026-12-01, fuso -03). Preços/estoque citados são o retrato dessa data — conferir o catálogo atual antes de reutilizar.
> **Fundação lida antes da análise:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md`, `~/workspace/qc/REGRAS.md`, `~/workspace/custom-skills/reels-narrados/SKILL.md`, `~/workspace/custom-skills/gta-cinematico/SKILL.md`, `/opt/muse/skills/transcribe-recordings/SKILL.md`.

## Regras que valem por cima de tudo

- **Regras nº 0–4 do QC** (texto integral em `mimi-criativos/BRAND-CONTEXT.md` e `~/workspace/qc/REGRAS.md`): (0) toda imagem deriva SEMPRE da foto real do produto anexada — nunca gerar frasco aleatório nem alterar frasco/rótulo/cor/formato; sem foto modelo, parar e avisar; nunca escrever texto na imagem gerada; (1) padrão J'adore; (2) nunca colar a foto num fundo — o perfume nasce integrado à cena; (3) metadados da MiMi, nunca metadados de IA (9 dos 12 vídeos GTA trazem `encoder: Google` — substituir antes de republicar); (4) movimento em vídeo: nada de pan lateral, vai-e-vem, tremor, passo marcado ou slide-in — exceção: o Ken Burns com easing aprovado no reel v2.
- **Os prompts reconstruídos descrevem o que foi medido nos vídeos recebidos; não são os prompts originais nem opções para vídeos novos.** Os movimentos de câmera citados nos detalhes (zoom, pan, órbita, tracking) são medições do que já existe no disco. Para vídeos novos vale a Regra nº 4, salvo o Ken Burns acima.

## O que é, quando e como usar

Análise dos **21 vídeos do QC** (9 reels narrados + 4 clipes GTA + 8 do filme GTA): descrição visual por frames, narração transcrita, prompt provável de cada um, divergências e os 4 moldes de reutilização (abaixo).

Usar para: reutilizar o padrão de um vídeo aprovado (moldes 1–4); conferir narração, duração, formato ou metadados antes de republicar/referenciar; conferir a atribuição de cena dos clipes GTA (C01–C04, por conteúdo) ou as divergências.

Para criar um vídeo novo: partir de um molde abaixo, trocando só produto, notas, preço e ocasião, sempre com a foto real como base, Veo Fast por padrão e storyboard em 5 beats antes de gerar. Para o registro completo de um vídeo (frames, narração com tempos, prompt reconstruído), abrir o arquivo de detalhe correspondente em "Detail Files".

Não fazer: reutilizar o card final do Morning Routine J'adore com "R$75" sem confirmar com o Elton (catálogo e Regra nº 1 dizem R$70 — Divergência 1); completar por invenção as cenas/batidas que não chegaram (C05–C08, batidas 5–17); usar como narração confirmada os 2 segmentos com ressalva (Bareeq "E o dia todo seu." e Coco "Qual é o seu toque final?") sem rever o trecho do vídeo.

## Método e resultado em números

- 21 vídeos verificados no disco: 9 em `~/workspace/qc/reels/`, 12 em `~/workspace/qc/videos/` — nenhum a mais ou a menos que a lista da tarefa.
- Duração/dimensões medidas com `ffprobe` (não copiadas das skills): todos MP4 H.264; reels com AAC 44,1 kHz estéreo, GTA com AAC 48 kHz estéreo — exceto o Good Girl, **sem faixa de áudio**.
- Frames extraídos com `ffmpeg` para `/tmp` (nunca para o QC): 5 por vídeo + amostragem densa (1 fps nos reels curtos, 1 frame/3 s nos longos). A descrição visual nos detalhes é o que foi **visto nos frames**, não inferido dos nomes.
- Transcrição com faster-whisper (`small`, CPU, int8, VAD, `pt`), cada uma **cruzada com a legenda queimada**: onde o Whisper errou por causa da trilha (ex.: "Amanhã" por "A manhã"), a legenda confirma a correção — casos marcados nos detalhes. **Nenhuma narração foi inventada.**
- Atribuição de cena dos 4 clipes GTA feita só depois de conferir o conteúdo (Parte B, no detalhe GTA).
- Legendas queimadas: os 9 reels têm (branco com contorno preto, parte inferior); nenhum vídeo GTA tem.
- **Narração transcrita com confiança: 7** (Euphoria, Flower, 212 VIP Rosé, Bareeq Al Dahab, Morning Routine J'adore, Morning Routine Qaed corrigida, Virada de Natal Coco). **Sem transcrição: 14** — 1 sem áudio (Good Girl, só legenda) + 13 com trilha musical/ambiente sem fala (corredor + 12 GTA).
- **Duração total medida:** reels 167,0 s · GTA 117,1 s · **total 284,1 s**.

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

## Formatos encontrados

- **Formato A — "Hero animada" (R1–R4):** UMA imagem hero animada com zoom suave com easing (Ken Burns do reel v2) + narração em 2 falas; 7,6–10,8 s. (Pan/órbita medidos em vídeos recebidos são registro, não opção nova.)
- **Formato B — "Morning Routine / beats" (R5–R8):** 5–7 cenas/cards em sequência (capa → notas → detalhe → causa → pergunta → fechamento com preço), com progressão em % nos Morning Routines; 24,3–30,9 s.
- **Formato C — "Corredor" (R9):** cena única cinematográfica sem narração — é o mesmo material do clipe W04/F6 do filme GTA (Divergência 2).
- **GTA clipes (G1–G4, 16:9):** cenas C01 cidade, C02 protagonista, C03 experiência/interior, C04 Hypnotic Poison 027, nesta ordem por conteúdo; C05–C08 não chegaram.
- **GTA filme (F1–F8, 9:16):** batidas 1–4 (C01→W01→C02→W02→W03→W04→C04→W05); batidas 5–17 não chegaram. Sem narração nem legenda, só trilha. Tatuagem no antebraço esquerdo da protagonista visível em W03 (F5) e W05 (F8); não há versão sem tatuagem no disco, não regenerar sem pedir ao Elton.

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
2. **Vídeo:** clipes de 7,93 s (cenas) ou 10,03–17,86 s (caminhadas); um único movimento de câmera por clipe — nos clipes recebidos: pan, push-in, travelling por trás ou dolly (ver detalhe GTA); para clipes novos, usar só push-in lento, travelling ou dolly — sem pan lateral, sem vai-e-vem, sem tremor; sem cortes internos; **sem narração, só trilha musical**.
3. **Estrutura do filme:** batidas alternadas C (cena) e W (caminhada): C01 cidade → W01 chegada → C02 protagonista → W02 o olhar → W03 entrando → W04 prateleiras → C04 perfume → W05 com o perfume → (batidas 5–17 não recebidas).
4. **Texto:** nunca na imagem gerada; o texto da cena ("HYPNOTIC POISON — O VENENO QUE VICIA.") é composto depois, no builder.
5. **Formatos:** clipes de cena 16:9 horizontal (1280x720); filme 9:16 vertical (720x1280). Não cortar um para o outro sem aprovação do Elton.

## Molde 4 — Corredor da loja (R9/F6; 17,8 s; 9:16)
1. **Vídeo:** travelling acompanhando a protagonista pelo corredor da loja entre prateleiras iluminadas; ela se afasta e volta em direção à câmera; sem narração, só trilha; sem texto na imagem.
2. **Uso:** serve como "collection tour" (o formato que mais viralizou em 2026 segundo a skill) e como clipe W04 do filme GTA — é o mesmo material, não dois vídeos.

## Detail Files

- `~/workspace/custom-skills/prompts-mimi/ANALISE-VIDEOS-REELS.md` — Parte A completa (R1–R9): arquivo, duração, produto/catálogo da época, descrição por frames, notas no cenário, narração transcrita com tempos e confiança, texto em tela, prompt provável e observações QC de cada reel. Abrir com `muse.read` ao reutilizar ou conferir um reel específico.
- `~/workspace/custom-skills/prompts-mimi/ANALISE-VIDEOS-GTA.md` — Partes B e C completas (G1–G4 clipes 16:9, F1–F8 filme 9:16): atribuição de cena por conteúdo, descrição por frames e prompt provável de cada clipe. Abrir com `muse.read` ao reutilizar ou conferir uma cena/batida GTA.
- `~/workspace/custom-skills/prompts-mimi/ANALISE-VIDEOS-MEDICOES.md` — método completo, resultado em números, confiança das transcrições e limites da evidência (a tabela-resumo e os metadados de container ficam acima, neste arquivo). Abrir com `muse.read` ao auditar uma medição, metadado ou transcrição.
