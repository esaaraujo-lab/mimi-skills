---
name: reels-narrados
description: Reels narrados da MAISON de MiMi — vídeos verticais 9:16 com narração, rotina e história do perfume, a partir da foto real do produto.
---

# Reels Narrados — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens/vídeos enviados pelo dono para `~/workspace/qc/` são APROVADOS e são o padrão de referência.

## 1. O que é

Reels verticais 9:16 com narração em português (voz da Fabiana), rotina e história do perfume, sempre a partir da foto real do produto. Dois formatos: **hero animada** (7,6–10,8 s, 1 cena + 2 falas) e **Morning Routine / beats** (24,3–30,9 s, 6–7 cards com progressão em %). Os moldes de reutilização estão em `~/workspace/custom-skills/prompts-mimi/ANALISE-VIDEOS.md` (Moldes 1, 2 e 4).

## 2. Quando usar

- Criar um Reel narrado novo (hero animada ou Morning Routine) para um perfume do catálogo.
- Reutilizar um Reel já aprovado do QC como referência de formato, narração ou estrutura.
- Criar legenda para um vídeo da loja (ex.: vídeo do corredor).

## 3. Como usar (passos, comandos, caminhos)

### 3.1 Formato

- **Vídeo vertical 9:16, MP4 (H.264 + AAC), 720x1280** — exceto o vídeo do corredor da loja, que é 480x864 (ver abaixo).
- Durações verificadas no disco: de 7,6s a 30,9s (ver tabela). Não há um padrão único de duração: cada Reel tem a duração da sua narração/rotina.

### 3.2 Referências em ~/workspace/qc/reels/ — 9 vídeos

| Reel | Pasta | Duração | Dados verificados |
|---|---|---|---|
| Euphoria (18/11, narrado) | `reels/euphoria/` | 7,6s | Metadados do arquivo: criado 17/11 23:08 UTC, título "MAISON de MiMi", artista Maison de MiMi, © Maison de MiMi |
| Morning Routine J'adore (teste) | `reels/morning-routine-jadore/` | 30,5s | + 3 slides de progresso em `carrossel/morning-routine-jadore/` (0% / 20% / 40%) |
| Morning Routine Qaed (19/11) — **VERSÃO CORRIGIDA, usar esta** | `reels/morning-routine-qaed-corrigida/` | 30,9s | + slides 3 e 7 refeitos em `carrossel/morning-routine-qaed-corrigida/`: slide 3 "40% — O frasco aberto. O poder já está com você."; slide 7 "100%. O último spray. O dia é seu.", Qaed Al Fursan R$260, 90ml. Esta versão substitui qualquer versão anterior do Morning Routine Qaed. |
| Flower by Kenzo | `reels/flower/` | 10,8s | Rosa, violeta e baunilha, 25ml, R$75 |
| Coco — Virada de Natal | `reels/virada-natal-coco/` | 24,3s | Laranja, jasmim e baunilha, 25ml, sem estoque — sem preço (o vídeo não mostra preço). **Variante "Virada" do Morning Routine** (ver §3.3): os % marcam a transformação do cenário, não a rotina — 0% "Um dia comum. Nada de especial." (cena neutra, flores soltas) → 60% "É hora de virar." (árvore de Natal e neve entram) → 100% "Pronta para a festa." (cena de Natal completa). Legenda queimada embaixo (Poppins Bold, contorno preto — ver `legendas-instagram`). |
| Bareeq Al Dahab | `reels/bareeq-al-dahab/` | 24,8s | Laranja/bergamota/oud, 100ml, R$257. Carrossel com só 3 slides em `carrossel/bareeq-al-dahab/` (capa, notas, detalhe) |
| 212 VIP Rosé | `reels/212-vip-rose/` | 10,2s | 25ml, R$75, em estoque |
| Good Girl | `reels/good-girl/` | 10,0s | Reel legendado. Preço/ml não informados nos encaminhamentos — **lacuna** |
| Vídeo do corredor da loja | `reels/video-legenda-pedido/` | 17,8s, 480x864 | Mulher caminhando por corredor de perfumaria com prateleiras cheias. **Nenhum perfume específico nem preço aparece no vídeo** — não inventar produto nem preço. Legenda criada em `reels/video-legenda-pedido/legenda.txt` |

### 3.3 Sistema visual e de narração

- Abertura com a imagem hero (foto real do produto, padrão J'adore — bege só no padrão J'adore; peças novas abrem na base azul #1A2E5A, 60-30-10) como primeiro frame.
- Narração em português, vendendo o que o perfume CAUSA, não o frasco (Regra do BRAND-CONTEXT).
- Narração com a voz clonada da Fabiana (MiniMax, conta pessoal — autorizado por ela em 02/12/2026): o áudio é fundido com o vídeo narrador e o vídeo final leva os metadados da MiMi (título/artista/copyright "Maison de MiMi").
- **Voz cruzada Aria/Helio (nov #14, aplicada por ordem do dono 13/12/2026):** nos Reels narrados em POV do desejo, perfume masculino → voz feminina sensual (Aria, voz da MiMi); perfume feminino → voz masculina sensual e provocante (Helio); unissex → Aria (padrão da marca). A voz é a pessoa que sente o perfume no outro ("quando ele passa, eu sinto...") e o texto da narração acompanha esse POV. Tom sensual e elegante, nunca vulgar (regras do Instagram). Convive com a voz clonada da Fabiana: dicas/verdades/conselhos seguem na voz dela; a cruzada é o formato POV. Não altera a voz de conversa da Muse.
- Morning Routine: progressão em % ao longo do vídeo (0% → 100%), com os slides de progresso como apoio visual.
- **Variante "Virada" (sazonal) do Morning Routine** — os % marcam a transformação do cenário, não a rotina: 0% cena neutra ("Um dia comum. Nada de especial.") → ~60% a virada ("É hora de virar." — o cenário sazonal entra: árvore de Natal, neve) → 100% cena transformada ("Pronta para a festa."). O frasco fica fixo no mesmo lugar o vídeo todo; só o cenário muda. Referência: Coco — Virada de Natal (`reels/virada-natal-coco/`, 24,3s, sem estoque, sem preço). Para uma virada nova: outro perfume + outra data/estação (nunca repetir Coco/Natal — conferir POSTADOS), 3 beats com as mesmas marcas de %.
- Legenda padrão criada para o vídeo do corredor (arquivo `reels/video-legenda-pedido/legenda.txt`): "Tem lugar que a gente entra e já sabe: aqui tem um cheiro que é a sua cara. ✨ / Na MAISON de MiMi, cada prateleira é uma história — Brand Collection 25ml e os perfumes árabes mais marcantes, do doce ao intenso, do dia a dia à festa. / Vem encontrar o seu: fabiana.eu.org — link na bio. / #maisondemimi #perfumesarabes #brandcollection #perfumeimportado" + os 4 links da regra 12 no fim. **Atenção: a legenda original criada trazia a frase "Comenta PERFUME que eu te mando o link por DM" — essa frase foi REMOVIDA aqui porque a regra 6 do BRAND-CONTEXT proíbe pedir "comenta X que eu te mando o link". Não reutilizar a versão original. PENDENTE (fora desta skill): o arquivo `legenda.txt` no QC ainda contém a frase original e precisa da mesma correção.**

### 3.4 Como criar um novo Reel narrado

1. Pedir ao dono: foto real do produto, roteiro/narração (ou o tema), notas, ml, preço e a duração pretendida. Sem a foto modelo, parar e avisar.
2. Storyboard em 5 beats antes de gerar qualquer imagem (BRAND-CONTEXT, regra 3).
3. Gerar a hero e as variações a partir da foto modelo, sem texto na imagem; o vídeo usa a hero como primeiro frame.
4. Narrar em português (voz clonada da Fabiana via MiniMax, conta pessoal), vender a causa/sensação, conferir preço/ml/notas; fundir o áudio com o vídeo narrador.
5. Aplicar os metadados da MiMi (Regra nº 3), conferir contra as referências, e enviar ao dono para aprovação. Nada é publicado sem ele aprovar.

## 4. Regras do QC que se aplicam

- **Regras nº 0–4 do QC** — ver o texto integral em `mimi-criativos/BRAND-CONTEXT.md` (§0, §1, §9, §7/§10) e na skill `qc` (`~/workspace/qc/REGRAS.md`): nº 0 imagem modelo (todo Reel deriva da foto real; sem foto modelo, parar e avisar; nunca escrever texto na imagem gerada); nº 1 padrão J'adore (bege só no padrão J'adore — a base das peças novas é o azul #1A2E5A, 60-30-10); nº 2 nunca colagem; nº 3 metadados da MiMi (para vídeo, título/artista/copyright "Maison de MiMi" — nunca marca de gerador de IA); nº 4 movimento em vídeo (a imagem não se movimenta — nada de zoom, pan, slide-in, rotação, jitter, passo marcado ou balanço; **exceção: o Ken Burns com easing — zoom suave + deriva — aprovado pelo dono em 03/12/2026 no reel v2, ver skill `reels-transicoes`**; o proibido é o pan lateral, o vai-e-vem e o tremor).
- **Regra 6 do BRAND-CONTEXT:** nunca pedir "comenta X que eu te mando o link" — CTAs permitidos: salvar, marcar uma amiga, chamar no DM ou no WhatsApp (11) 95854-6078, ver no site fabiana.eu.org.
- **Regra 11:** perfume sem estoque vai sem preço em lugar nenhum; CTA "chama no DM ou no WhatsApp (11) 95854-6078".
- **Regra 12:** toda postagem termina com os 4 links (Instagram, loja, Marketplace, Facebook), nesta ordem.
- Nunca inventar frasco, notas, ml ou preço. Nunca publicar sem aprovação do dono.

## 5. O que NÃO fazer

- Vídeo que não começa com a hero do produto real; frasco inventado, distorcido ou colado (Regras nº 0 e 2).
- Narração com preço, ml ou notas inventados; promessa de fixação absoluta.
- Versão errada do Morning Routine Qaed (a anterior à corrigida).
- Metadado/marca de gerador de IA no vídeo, ou metadados da MiMi ausentes nas imagens de apoio (Regra nº 3).
- Duração ou formato fora do 9:16 sem motivo aprovado.
- Movimento proibido pela Regra nº 4: pan lateral, vai-e-vem, tremor, passo marcado, slide-in, zoom (salvo o Ken Burns com easing aprovado no reel v2).
- CTA "comenta X que eu te mando o link" (regra 6) — ver a legenda do corredor corrigida na §3.3.

## O que viralizou esta semana (24–30/11/2026)

Ver a nota única datada em `~/workspace/custom-skills/viral-mundial/SKILL.md` — seção "Nota — O que viralizou esta semana (24–30/11/2026)" (fonte única; esta seção foi centralizada lá em 02/12/2026, P10 — incluindo o conflito "comenta PERFUME × regra 6" — RESOLVIDO: PROIBIDO (regra 6, sem exceção, o dono 03/12/2026)).

## Enriquecimento operacional (13/12/2026)

### Roteiro antes de renderizar (5 beats, texto conferido)
1. Gancho 0–3s falado + escrito na tela (≤8 palavras, família erro/desafio/prova/história — `ganchos-virais` §4.6; ex. G11 "Pare de esfregar os pulsos"). Primeiro frame = hero da foto real.
2. Corpo 1 ideia por beat vendendo a causa/sensação, não o frasco (nov #1); notas/ml/preço só do catálogo; esgotado sem preço em narração, card e legenda (Coco Virada é o modelo).
3. Voz: dicas/verdades/conselhos na voz clonada da Fabiana; formato POV do desejo usa voz cruzada Aria/Helio (masculino→Aria, feminino→Helio, unissex→Aria; sensual elegante, nunca vulgar) — texto acompanha o POV ("quando ele passa, eu sinto...").
4. Legenda queimada padrão v2 (nov #3): creme sem caixa preta no reel narrado / Poppins Bold 46px com contorno na rota ffmpeg (`legendas-instagram` decide o dispositivo), produto inteiro sem corte em todos os quadros, transições suaves xfade, nunca estática passada por vídeo.
5. Movimento Regra nº 4 (0,75x, sem balanço/tremor/vai-e-vem); Girl Zoom In permitido como formato nomeado. Metadados MiMi no vídeo; legenda do post com CTA permitido + 4 links.

### Formatos com molde pronto
Hero animada 7,6–10,8s (1 cena + 2 falas; ex. Flower 10,8s, 212 VIP Rosé 10,2s) e Morning Routine/Virada 24–31s (6–7 cards, % de progresso; Qaed corrigido, Bareeq 24,8s). Moldes em `prompts-mimi/ANALISE-VIDEOS.md`; prompt de vídeo em `prompts-mimi` §3.4 (3 beats/clipe, personagem primeiro, câmera depois, keyframes N+1).

### Erros registrados
- Legenda do corredor com "Comenta PERFUME que eu te mando" — removida por regra 6; nunca reusar a versão original (arquivo no QC ainda pendente de correção, §3.3).
- Versão antiga do Morning Routine Qaed; preço/nota inventados; promessa de fixação absoluta; marca de gerador no arquivo.
- Repetir gancho/perfume do POSTADOS; gancho que o roteiro não cumpre.

### Aceite
Roteiro conferido contra catálogo, hero real no frame 1, voz certa para o formato, legenda legível no celular, QC/aprovação, POSTADOS. Comandos: `comandos-muse-mimi` 27, 44, 107, 110.

## Voz: Chatterbox e Handy avaliados (reel DguiD4wBC13, 13/12/2026)

> **Chatterbox APOSENTADO (o dono, 15/12/2026)** — não cabe na RAM da VM e o projeto está sem manutenção; registro abaixo é histórico.

- **Chatterbox** (resemble-ai/chatterbox, MIT): clona voz de 5–10s e tem
  modelo pt-BR, mas os pesos somam ≈3,2GB + torch — não cabe nos
  1,1–1,7GB livres típicos da VM; não instalado. Projeto aposentado
  (ago/2026, arquivo MIT, marca d'água Perth na saída). Narração final
  segue voz clonada da Fabiana; rascunho segue Kokoro
  (`tools/voz-cortes/`). Revisitar só se a VM ganhar RAM/GPU.
- **Handy** (cjpais/Handy, MIT): ditado desktop offline tipo Wispr Flow
  — útil no computador do dono, inútil na VM headless; transcrição da
  casa segue faster-whisper local. Detalhe: skill `ferramentas-ia`.

## Gate de aprovação e QA (kurbaitaev/ghost-editor, MIT, auditado 14/12/2026)

Nome na imagem vinha errado (`kurbaiteev` 404). Só método; não instalar (Mac, ~4GB, frames p/ Gemini).
- Folha de aprovação (frame por beat + legendas + timeline) → o dono aprova → preview 720×1280 → master; máx. 3 rodadas de correção.
- Corte em tempo de palavra (−0,10/−0,15s início, +0,20/0,30s fim, respiro ~0,2s); re-transcrever o áudio cortado p/ auditar repetições escondidas.
- QA: −14 LUFS/−1,5 dBTP, legenda ≥48px contraste ≥3:1, nada sobre o rosto, últimos 0,4s sem flash, silêncio >0,8s na fala é defeito.
- Correção do dono vira regra registrada reutilizável. Detalhe completo em `edicao-video`.

## Overlay sincronizado à fala (reel @descomplicandosites, 14/12/2026)
Nome citado na narração (perfume, nota, preço em estoque) aparece na
tela no momento da fala, pelos timestamps do faster-whisper, com
fonte/cores MiMi, fora do frasco/rosto e da safe zone. Plano de
edição em texto aprovado antes do corte; preview barato antes do
master. Detalhe e estrutura de pastas do projeto em `edicao-video`.

## Loop storytelling 4 passos (método @boltbr, adaptado 27/12/2026)

Referência: reel DhagGS5yqST. Método adaptado, sem copiar texto,
cena ou áudio. Estrutura de retenção em loop para reel narrado
MiMi (Fabiana primeira pessoa, foto real integrada, 0,85x cortes,
sons alternados, sem preço em tela/fala):

1. **Jogo/prazo (0–3s):** abrir no meio de uma situação com
   relógio — compromisso, chegada, escolha antes de sair. O
   prazo é da cena, nunca urgência de venda inventada.
2. **Grande pergunta:** a dúvida que a cliente realmente tem
   ("vai pesar?", "some em uma hora?") dita em voz alta e na
   tela, ≤8 palavras. É a promessa do reel: o roteiro cumpre.
3. **Drible A→B:** a resposta esperada (A) é desviada pela
   prova do catálogo (B) — notas por andar, ocasião, fixação
   do campo. Um drible por reel; prova, não adjetivo.
4. **Novo gancho no fecho:** última frase reabre o loop com
   outra pergunta/situação que só o próximo reel responde,
   sem funil "comenta X". CTA DM/WhatsApp + salvar.

Regras: prazo e pergunta honestos, notas/ml/fixação só do
catálogo, estoque reconferido no slot, preço só na legenda
com estoque. Testar um G por vez, registrar POSTADOS.

### Exemplo — Badee Al Oud for Glory (estoque 26/12: 100ml, qtd 2, fixação até 12h)
- Jogo/prazo: "Faltam dez minutos pra eu sair. E agora?"
- Grande pergunta: "Oud de noite pesa demais?"
- Drible A→B: "Eu achava que sim. Aí vem açafrão e lavanda
  primeiro, oud e rosa damascena no meio, âmbar no fundo.
  Não é peso: é presença que fica até 12h no catálogo."
- Novo gancho: "Mas e de manhã, ele aguenta o calor? Isso
  eu te mostro no próximo." + CTA DM/WhatsApp.

## Banco 50 reels — dores/desejos/perguntas (método @caiomktviral, adaptado 27/12/2026)

Método adaptado, sem copiar texto/cena/áudio: banco de
**20 dores (D01–D20) + 20 desejos (J01–J20)** da cliente MiMi
→ **50 perguntas (P01–P50)** → **50 roteiros curtos da Fabiana
(R01–R50)**, primeira pessoa, até 90s (alvo 35–60s a 0,85x),
distribuição 70-20-10 (35 desejo · 10 história · 5 venda).

Arquivo completo: `~/workspace/your_files/banco-50-reels-mimi-dores-desejos-perguntas-roteiros.md`
(dores, desejos, perguntas e os 50 roteiros com exemplo de
perfume por roteiro).

Regras do banco: notas/ml/fixação só da ficha do catálogo,
preço nunca em tela/fala (legenda só com estoque reconferido
no slot), sem promessa de fixação absoluta, sem funil
"comenta X", CTA DM/WhatsApp + salvar, foto real integrada,
QC MiMi único + zoom 100%, 1 roteiro por slot sem repetir
perfume+gancho do POSTADOS, registrar G+slot. Nada do banco
está postado nem agendado; produzir só com aprovação.

## Resultado / pessoa / caminho (método @gabeberaldo, adaptado 27/12/2026)

Referência: reel DhYsgZRAY_U. Antes de gravar, preencher 3 linhas
e juntar numa frase-gancho; método reescrito, sem copiar texto.

- **Resultado:** o que muda para quem assiste, com número só se
  real (catálogo/estoque/avaliação verificada: ex. fixação do
  campo, 25ml, 4,96/5 em 200 avaliações). Número inventado reprova.
- **Pessoa:** uma pessoa só, nunca "minhas clientes" genérico.
  Na MiMi: a Fabiana em primeira pessoa (experiência dela) ou
  cliente real identificável com depoimento verdadeiro registrado.
  **Nunca inventar depoimento, nome, antes/depois ou elogio.**
  Sem pessoa real, a pessoa é a Fabiana testando/decidindo.
- **Caminho:** o que levou até lá e é o que o vídeo mostra —
  notas por andar do catálogo, ocasião, aplicação, escolha entre
  dois frascos reais em estoque.
- Frase-gancho: "[pessoa] saiu de [antes] para [depois], e tudo
  começou com [caminho]." Teste: ler em voz alta; se nem a
  Fabiana quiser saber o resto, trocar o resultado, não enfeitar.
- Combina com loop 4 passos (jogo/pergunta/drible/novo gancho) e
  70-20-10: resultado desejo, pessoa história, caminho prova;
  venda só nos 10%, preço só legenda estoque reconferido.
- Exemplo honesto (sem depoimento): "Eu saí do perfume que some
  antes do almoço para um que fica até 12h, e tudo começou
  trocando a família: açafrão e lavanda, oud e rosa damascena,
  âmbar no fundo." (Badee, fixação catálogo; conferir estoque.)
