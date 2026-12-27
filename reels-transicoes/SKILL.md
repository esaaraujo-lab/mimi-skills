---
name: reels-transicoes
description: Reels com transições cinematográficas da MAISON de MiMi — ffmpeg (xfade + Ken Burns), legendas queimadas e narração, a partir da foto real do produto e dos dados do catálogo.
---

# Reels com Transições Cinematográficas — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todo Reel deriva da foto real do produto (Regra nº 0); nunca inventar frasco, notas, ml ou preço; metadados da MiMi no vídeo final (Regra nº 3); nada é publicado sem aprovação do dono.

## Fontes (GitHub — buscadas e convertidas em 03/12/2026)

| Fonte | O que trouxe |
|---|---|
| [tbowman01/simona-ai-computer-operator — skill ffmpeg](https://github.com/tbowman01/simona-ai-computer-operator/blob/HEAD/.claude/skills/ffmpeg/SKILL.md) | Ken Burns com zoompan em 4K interno + downscale (corrige o jitter); `d=200` contra o reset do loop; xfade encadeado passo a passo com offsets dinâmicos; modos B1 (uma narração sobre todos os slides) e B2 (voz por slide); legendas queimadas com `subtitles=`; regras de efeito por conteúdo |
| [alver/memory-ball-video — create_video.py (MIT)](https://github.com/alver/memory-ball-video) | Script pronto: 16 transições xfade, fusão por rodadas de pares com offset dinâmico, modos de escala (crop/pad/blur/stretch), música em loop |
| [hingyeung/photo-slideshow-skill](https://github.com/hingyeung/photo-slideshow-skill) | Ken Burns ciclando zoom-in/out e pan; crossfade pré-assado em PIL para não estourar memória em cadeias longas de xfade |
| [efepius/B2Kedits](https://github.com/efepius/B2Kedits) | Referência de transições: 35+ xfade, transição customizada (glitch), textos animados, LUT/grading, ducking de áudio; projeto xfade-easing (100+ transições GLSL) |
| [scriptituk/xfade-easing](https://github.com/scriptituk/xfade-easing) | Easing + 50+ transições GLSL para o xfade nativo, sem compilar ffmpeg: o expr é sempre **easing + ";" + transição** (ex.: `st(0,if(lt(P,0.5),4*P^3,1-4*(1-P)^3));<transição>`). Sem o easing o `ld(0)` não anda e a transição vira um corte seco (achado no teste v2). Expressões pré-geradas em `expr/eased-transitions-yuv420p-inline.txt` (82 transições); GLSL é lenta (~2s por frame de transição) — no máximo 1 por reel. Expressões custom exigem `-filter_complex_threads 1` |
| [KyaniteLabs/kinocut — skills/kinocut/SKILL.md](https://github.com/KyaniteLabs/kinocut) | MCP/CLI de edição guardada: preflight antes de renderizar, quality check com fail-closed, review humano antes de liberar, `video_duck_audio`, `video_mix_audio`, cortes travados no BPM da música. Ideias adotadas: preflight + release check no script |
| [gl-transitions — clone local v3.5.0](https://github.com/gl-transitions/gl-transitions) | Repertório oficial de transições GLSL (447 shaders, MIT). Curadoria MiMi-safe com descrições/tags em `TRANSICOES-MIMI-SAFE.md` (71 transições; 15 com port pronto no xfade-easing). Vetados: tudo que treme, balança, gira ou dá glitch. Clone em `~/workspace/tools/reels-mimi/gl-transitions/` (só leitura — não editar o clone) |
| `instagram-agent-skill/skills/ig-reel` (já no workspace) | Estrutura do Reel: hook 0–2s, stake, corpo (1 ideia por beat), payoff nos últimos 3s, loop ecoando o hook; texto na tela ≤6 palavras por card; safe zone; `hookscore.py` e `beats.py` |

## O script — `~/workspace/tools/reels-mimi/gerar_reel.py`

```bash
python3 gerar_reel.py --id bc-031 --nome Chance --fotos <pasta-dos-slides> \
 --saida reel-chance.mp4 [--duracao 3] [--transicao 0.6] \
 [--audio narracao.wav] [--musica musica.mp3] [--gl GL_CROSSWARP] \
 [--sem-grade] [--plano]
```

- `--plano`: só mostra o plano (texto, beats, transições) sem gerar.
- `--audio`: narração (MiniMax, voz clonada da Fabiana — ver `reels-narrados`). Sem ele, o vídeo sai sem trilha de voz; as legendas continuam.
- `--musica`: música de fundo. Com narração + música, a música abaixa sob a voz (ducking por sidechain: `sidechaincompress=threshold=0.01:ratio=8:attack=200:release=1000`, música a 0.5).
- `--gl`: transição GLSL do meio do reel (padrão `GL_CROSSWARP`; outras: `GL_CUBE`, `GL_SWIRL`, `GL_RIPPLE`, `GL_DIRECTIONALWARP`, `GL_MOSAIC`). Lenta — 1 por reel.
- `--transicoes "A,B,C"`: lista explícita de transições (um nome por junção) — substitui a rotação automática e o `--gl`. Serve para testar transições novas; o script valida os nomes no arquivo de expressões e recusa os que não existem.
- `--sem-grade`: pula a grade cinematográfica.
- Saída: **720x1280, 25fps, H.264 yuv420p, +faststart**, metadados MiMi (título/artista/copyright). Gera junto o `.srt` e o `-roteiro.txt`. Ao final roda o release check por plataforma (duração, 720x1280, 25 fps, H.264 yuv420p, quadro não em branco; com áudio, sincronia A/V e loudness perto de -14 LUFS); se falhar, avisa antes de postar.

## Modelo de texto (marketing + dados do perfume)

O roteiro nasce do catálogo, nunca inventado. Os 4 beats espelham o carrossel v5:

1. **Capa (hook):** `{Nome}. {notas de topo} que abrem o dia.` — o gancho em 2 segundos.
2. **Notas:** `No coração, {coração}. No fundo, {fundo}.`
3. **Detalhe:** `{ml}. Fixação de {fixação}.`
4. **Causa + CTA:** `Suave como um abraço, presente o dia todo.` + CTA — sem estoque: `Chama no DM ou no WhatsApp` (sem preço); em estoque: `R${preço} — chama no DM`.

Texto na tela (card): no máximo 6 palavras; hook no frame 1; dentro da safe zone (em 720x1280: nada acima de y=153 nem abaixo de y=960, e a direita 153 px livre). Legendas queimadas no corpo — a maioria assiste muda primeiro.

## Técnicas de transição (o que faz ficar cinematográfico)

- **Ken Burns com easing:** cada foto vira um clip com zoom lento (zoom-in na abertura, zoom-out no fechamento, alternando). Zoompan roda em resolução interna 2x (1440x2560) e desce para 720x1280 — sem isso o zoom treme (jitter). `d=200` impede o reset do loop no meio do clip. O zoom usa smoothstep (`3u²-2u³`) — começa e termina devagar — com leve deriva diagonal (±24 px).
- **xfade com easing (v2):** o ffmpeg 8.1.2 tem 57 transições nativas + custom. O script usa as expressões do xfade-easing (arquivo `expr/eased-transitions-yuv420p-inline.txt`, clonado em `~/workspace/tools/reels-mimi/xfade-easing/`): **o expr é sempre easing cúbico + ";" + transição** — sem o easing, a transição vira um corte seco. Rotação por família, sem repetir 2 seguidas, com 1 transição GLSL no meio do reel (padrão `GL_CROSSWARP`; as built-ins com easing são rápidas, a GLSL é lenta). **A rotação de transições segue a curadoria MiMi-safe em `TRANSICOES-MIMI-SAFE.md`** (repertório oficial gl-transitions; nunca usar nada da lista de vetados). Transições curtas, 0,5–0,8 s (velocidade padrão dos vídeos é 0.75x). Fusão **sequencial** com offset dinâmico (lê a duração real do clip anterior com ffprobe) — nas rodadas de pares a transição do meio da lista caía no fim do vídeo.
- **Quadro — REGRA DO FFMPEG (o dono, 03/12/2026): NUNCA fundo desfocado da própria foto — é colagem (Regra nº 2 do QC) e reprova.** O quadro 9:16 é a foto em full-bleed com crop de cobertura (escala até cobrir e corta o excesso no centro; num slide 4:5, só os lados — topo e base ficam). Custo: frases largas nas bordas do slide podem perder as pontas (no Chance, a frase de baixo da capa perde o "O" e o "cê"); a correção definitiva é gerar frames 9:16 nativos a partir da foto do produto, ou encurtar a frase.
- **Grade cinematográfica (v2):** calor leve + contraste + vinheta + grão de filme (`eq` + `colorbalance` + `vignette=PI/5` + `noise=alls=5`), sutil para não brigar com o azul forte escuro #1A2E5A da MiMi (base 60-30-10). Aplicada **antes** das legendas, para o texto queimado continuar branco puro. `--sem-grade` pula.
- **Legendas:** `.ass` gerado dos beats (e `.srt` de referência). O `.ass` carrega `PlayResX: 720, PlayResY: 1280` — sem isso o filtro `subtitles` converte o `.srt` para ASS com um PlayRes padrão pequeno e FontSize/MarginV valem ~3,5x mais (legenda gigante, fora do lugar; testado 03/12/2026). Estilo MiMi: Poppins Bold 46 px, branca com contorno preto, embaixo com MarginV=160 (na faixa desfocada inferior, sem cobrir o produto). Frase longa vira 2 eventos dentro da cena (máx. 2 linhas). **A janela da cena é o passo (duração − transição), não a duração cheia** — com a duração cheia, o 2º evento de uma fala longa invadia a cena seguinte e duas legendas apareciam juntas (bug achado no teste v2). Gotcha: `MarginV` acima de ~200 no `.srt` faz o libass não renderizar nada neste build do ffmpeg.
- **Narração:** modo B1 — uma narração contínua sobre todos os slides (o caso da MiMi). O áudio entra com pad (`apad=whole_dur`) na duração exata do vídeo — sem `-shortest`, que cortava o vídeo quando a narração era mais curta (ark-director: pad trava a linha do tempo do áudio na do vídeo e evita drift). Sem áudio, o vídeo sai mudo e a narração é gerada depois no MiniMax e fundida com `--audio`. Com `--audio` + `--musica`, a música sofre ducking sob a voz. Preflight de áudio: narração/música medidas com ffprobe antes de renderizar (duração, sample rate, canais).

## O que reprova no QC para este tipo

- Vídeo que não começa com a hero do produto real; frasco inventado, distorcido ou colado (Regras nº 0 e 2).
- **Foto colada sobre um fundo desfocado da própria foto — é colagem e reprova (Regra do ffmpeg, o dono 03/12/2026).**
- Narração ou legenda com preço, ml, notas ou fixação inventados; preço aparecendo num perfume sem estoque.
- Nome de grife designer no texto ou na legenda (usar só o nome do perfume, ex.: Chance).
- Transição que corta o frasco ou texto fora da safe zone; legenda ilegível.
- Metadado/marca de gerador de IA no vídeo (Regra nº 3).

## Teste (03/12/2026)

Reel do Chance (bc-031, sem estoque) com os 4 slides do Lote 3: 720x1280, 10,2s, transições fade → dissolve → circleopen, legendas queimadas (.ass, Poppins Bold 46 px, MarginV=160), sem narração (MiniMax pendente). Arquivo em `~/workspace/tools/reels-mimi/teste-chance.mp4` (+ `.srt`, `.ass`, `-roteiro.txt`). Bugs encontrados e corrigidos no teste: (1) legenda gigante/deslocada — o `.srt` virava ASS com PlayRes pequeno; corrigido gerando `.ass` com PlayRes 720x1280; (2) `MarginV` acima de ~200 some com a legenda no libass deste build; (3) "até Até 8h" duplicado no card de detalhe.

## Teste v2 (03/12/2026, pedido do dono: transições mais cinematográficas + tirar o blur)

Reel do Chance refeito: 720x1280, 10,2s, 1,00 MB, transições **FADE → GL_CROSSWARP → CIRCLEOPEN** (todas com easing cúbico; o crosswarp é uma transição GLSL do xfade-easing — o frasco dobra numa lente durante a troca), Ken Burns com smoothstep + deriva diagonal, grade quente + vinheta + grão, release check OK. Arquivo em `~/workspace/tools/reels-mimi/teste-chance-v2.mp4` (+ `.srt`, `.ass`, `-roteiro.txt`). Bugs achados e corrigidos no v2: (1) sem o easing no expr, a transição vira corte seco — o expr é sempre easing + ";" + transição; (2) fusão por rodadas de pares trocava a ordem das transições na reprodução — agora é sequencial; (3) a janela da legenda era a duração cheia da cena e duas legendas apareciam juntas — agora é o passo (duração − transição). Limitação conhecida: o crop de cobertura corta as pontas das frases largas dos slides (a frase de baixo da capa perde o "O" e o "cê").
Ver também: `video-remotion` (template programático de reel, mesma espinha de 4 beats) e `motion-design` (timing e easing das transições).

## Enriquecimento operacional (13/12/2026)

### Receita de render (sem redescobrir bug)
1. Slides/frames 9:16 nativos da foto real quando possível; slide 4:5 entra com crop de cobertura full-bleed (nunca blur da própria foto = colagem). Frase larga na borda perde ponta no crop — encurtar a frase ou gerar frame nativo, não "aceitar" texto cortado.
2. Plano primeiro: `gerar_reel.py --plano` (beats capa→notas→detalhe→causa+CTA dos dados do catálogo), conferir texto/preço/estoque antes de renderizar.
3. Ken Burns com easing em resolução interna 2x + downscale (sem isso treme), `d=200`, smoothstep, deriva leve; xfade sempre easing cúbico + ";" + transição (sem easing vira corte seco); rotação MiMi-safe sem repetir 2 seguidas, no máx. 1 GLSL por reel (lenta); vetado tudo que treme, balança, gira ou dá glitch. Girl Zoom In: zoom contínuo nos detalhes/notas é o formato nomeado — não confundir com vai-e-vem.
4. Legenda .ass com PlayRes 720x1280, Poppins Bold 46px, MarginV=160 (acima de ~200 some neste build); janela da cena = duração − transição (senão duas legendas juntas); grade antes das legendas para o branco ficar puro.
5. Áudio: narração com pad na duração do vídeo (sem `-shortest` cortando), ducking da música sob a voz; preflight ffprobe de duração/sample rate/canais. Release check final (720x1280, 25fps, H.264, loudness ~-14 LUFS, quadro não em branco) antes de dizer pronto.

### Exemplo conferido
Chance bc-031 (sem estoque): v2 10,2s FADE→GL_CROSSWARP→CIRCLEOPEN com easing, sem blur, sem preço; limitação conhecida do crop na frase da capa registrada — modelo de como declarar limitação em vez de esconder.

### Erros a evitar
- Fundo desfocado, transição cortando frasco/texto fora da safe zone, legenda gigante por PlayRes errado, "até Até 8h" duplicado no card (conferir texto gerado do catálogo).
- Preço em esgotado, nome designer, metadado de IA, estática passada por vídeo.

### Aceite
Plano conferido, release check OK, assistir no celular (legenda, frasco inteiro, sem tremor), aprovação/semana aprovada, POSTADOS.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
