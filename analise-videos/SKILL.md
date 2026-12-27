---
name: analise-videos
description: Análise dos 21 vídeos do QC da MAISON de MiMi (reels narrados e GTA) — descrição visual, narração transcrita e prompt provável de geração de cada um.
---

# Análise dos vídeos — MAISON de MiMi (@maison.demimi)

## 1. O que é

Ponteiro para a análise canônica dos 21 vídeos do QC (9 reels narrados + 4 clipes GTA + 8 do filme GTA): descrição visual por frames, narração transcrita, prompt provável de geração de cada um, divergências encontradas e os 4 moldes de reutilização.

## 2. Quando usar

- Reutilizar o padrão de um vídeo aprovado do QC para criar um vídeo novo (moldes 1–4).
- Conferir narração, duração, formato ou metadados de um vídeo do QC antes de republicar ou referenciar.
- Conferir a atribuição de cena dos 4 clipes GTA (C01–C04, por conteúdo) ou as divergências registradas.

## 3. Como usar

O conteúdo desta skill vive em `~/workspace/custom-skills/prompts-mimi/ANALISE-VIDEOS.md` (cópia canônica). Ler lá; esta página existe só para o caminho continuar válido (espelho colapsado, P2, 02/12/2026).

- **Método:** 21 vídeos medidos com `ffprobe`/`ffmpeg`; transcrição com faster-whisper cruzada com a legenda queimada; atribuição de cena só depois de conferir o conteúdo de cada vídeo.
- **Moldes de reutilização:** Molde 1 hero animada, Molde 2 Morning Routine / beats, Molde 3 GTA cinematográfico, Molde 4 corredor da loja.

## 4. Regras do QC que se aplicam

- **Regras nº 0–4 do QC** — ver o texto integral em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc` (`~/workspace/qc/REGRAS.md`): nº 0 imagem modelo; nº 1 padrão J'adore; nº 2 nunca colagem; nº 3 metadados da MiMi (9 dos 12 vídeos GTA trazem `encoder: Google` — substituir antes de republicar); nº 4 movimento em vídeo (a imagem não se movimenta — nada de pan lateral, vai-e-vem, tremor, passo marcado ou slide-in; exceção: o Ken Burns com easing aprovado no reel v2).
- Os prompts reconstruídos são **prováveis**, não os originais — descrevem o que foi visto e medido, para gerar um vídeo equivalente.

## 5. O que NÃO fazer

- Tratar os prompts reconstruídos como os prompts originais dos vídeos.
- Usar como opção para vídeos novos os movimentos descritos nas medições (zoom/pan/órbita dos vídeos recebidos) — para vídeos novos vale a Regra nº 4, salvo o Ken Burns com easing aprovado no reel v2.
- Reutilizar o card final do Morning Routine J'adore com "R$75" sem confirmar com o dono — o catálogo e a Regra nº 1 dizem R$70 (ver `ANALISE-VIDEOS.md`, Divergência 1).
- Completar por invenção as cenas/batidas que não chegaram (C05–C08, batidas 5–17).
- Usar como narração confirmada os 2 segmentos transcritos com ressalva (Bareeq "E o dia todo seu." e Coco "Qual é o seu toque final?") sem rever o trecho do vídeo.

## Relacionadas

`prompts-mimi` (análise canônica) · `reels-narrados` · `gta-cinematico` · `edicao-video`

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
