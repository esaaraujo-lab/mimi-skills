# Análise dos vídeos — método, resultado e limites

> Detalhe de `ANALISE-VIDEOS.md`. Análise de 2026-11-30, medições em 2026-12-01 (-03).

## Método

- **21 vídeos verificados no disco** — 9 em `~/workspace/qc/reels/` e 12 em `~/workspace/qc/videos/`. Nenhum vídeo a mais ou a menos que a lista da tarefa.
- **Duração e dimensões medidas com `ffprobe`** (não copiadas das skills): todos são MP4 H.264; os reels têm AAC 44,1 kHz estéreo, os GTA têm AAC 48 kHz estéreo — exceto o Good Girl, que **não tem faixa de áudio**.
- **Frames extraídos com `ffmpeg` para `/tmp`** (nunca para o QC): 5 frames por vídeo + amostragem densa (1 fps) nos reels curtos e 1 frame/3 s nos reels longos. A descrição visual nos detalhes REELS e GTA é o que foi **visto nos frames**, não inferido dos nomes dos arquivos.
- **Transcrição com faster-whisper (modelo `small`, CPU, int8, VAD, idioma `pt`)**, seguindo a skill de transcrição (áudio decodificado com ffmpeg; o helper `transcribe_chunks.py` não pôde ser usado porque não há modelo local instalado nem `faster-whisper` no Python do sistema — instalado um venv temporário só para esta análise e removido depois). Cada transcrição foi **cruzada com a legenda queimada no vídeo**: onde o Whisper errou uma palavra por causa da trilha musical (ex.: "Amanhã" em vez de "A manhã"), a legenda visível no frame confirma a correção — esses casos estão marcados. **Nenhuma narração foi inventada.**
- **Atribuição de cena dos 4 clipes GTA feita só depois de conferir o conteúdo** de cada vídeo (ver detalhe GTA).
- **Legendas queimadas:** todos os 9 reels têm legenda queimada em branco com contorno preto na parte inferior. Nenhum vídeo GTA tem legenda.

## Resultado em números

| | Quantidade |
|---|---|
| Vídeos analisados | **21** (9 reels + 4 clipes GTA + 8 do filme GTA) |
| Narração transcrita com confiança | **7** (Euphoria, Flower, 212 VIP Rosé, Bareeq Al Dahab, Morning Routine J'adore, Morning Routine Qaed corrigida, Virada de Natal Coco) |
| Sem transcrição | **14** — 1 sem faixa de áudio (Good Girl, só legenda) + 13 com trilha musical/ambiente sem fala (vídeo do corredor + 12 GTA) |
| Duração total medida | reels 167,0 s · GTA 117,1 s · **total 284,1 s** |

# Notas de método e limites

- A transcrição usou faster-whisper `small` (int8, CPU, VAD, `language=pt`). Confiança por vídeo (logprob médio dos segmentos; quanto mais perto de 0, melhor): Euphoria −0,30; Flower −0,28; 212 VIP Rosé −0,32; Bareeq −0,41; J'adore −0,18/−0,28; Qaed −0,26/−0,40; Coco −0,28. Probabilidade de idioma pt = 1,00 em todos. Nos 13 vídeos com áudio mas sem fala, o VAD não encontrou nenhum segmento de voz — coerente com o áudio contínuo sem silêncios medido por `silencedetect` (0 pausas) e com a ausência de legendas nesses vídeos.
- Os textos de narração apresentados são a transcrição **corrigida pela legenda queimada visível nos frames** nos pontos em que o Whisper trocou palavras por causa da trilha (listados nos blocos R1–R8 do detalhe REELS). Nenhuma frase foi escrita sem apoio em áudio transcrito ou legenda visível.
- Os prompts reconstruídos são **prováveis**, não os prompts originais (que não vieram com os vídeos): descrevem o que foi visto e medido, no padrão MiMi, para que um novo vídeo equivalente possa ser gerado. Onde o vídeo mostra texto na tela (cards de notas/causa, preço), o prompt indica que o texto é composto depois, no builder — conforme a Regra nº 0.
- Arquivos de trabalho da análise (frames, áudios extraídos, transcrições JSON, venv de transcrição) eram temporários em `/tmp` e foram removidos — não fazem parte do registro.
