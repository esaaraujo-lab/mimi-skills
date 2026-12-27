---
name: gerador-cpu-sem-gpu
description: Gerar imagens e vídeos procedurais 100% CPU com Python (numpy+Pillow+ffmpeg), sem GPU/rede/chave/modelo. Use para fundos, posters, loops, capas e motion determinístico; foto real de produto continua na imagem-python/QC.
---

# Gerador CPU sem GPU — imagem e vídeo procedural

Ordem do dono 14/12/2026 23:35, após post de demos geradas por código.
Ferramenta: `~/workspace/tools/gerador-cpu/gerar_cpu.py` (código próprio).

## Auditoria de skills Claude no GitHub (14/12/2026)

| Repo | Licença | O que é | Uso |
|---|---|---|---|
| cloveric/claude-drawing-skill | MIT, 671★ | 83 estilos procedurais numpy+Pillow CPU, GIF draw-on | método de referência; nada copiado |
| hahzterry/shortbox (funkbox) | MIT | loops shader/posters/ads locais, fallback CPU llvmpipe, FastSD iGPU | referência; pesado p/ VM |
| NousResearch/hermes-agent ascii-video | NOASSERTION | vídeo ASCII CPU numpy/Pillow/ffmpeg | só método; licença não clara, não copiar |
| donghaozhang/video-agent-claude-skill | sem licença | APIs pagas (FAL/Vertex) | rejeitado: pago + sem licença |

Conclusão: já existe o método (pintar por código, seed determinística,
frames pipados pro ffmpeg). Adaptamos o método, não o código.

## Uso

```bash
python3 ~/workspace/tools/gerador-cpu/gerar_cpu.py imagem --estilo synthwave --texto "REBORN 338" --saida out.png
python3 ~/workspace/tools/gerador-cpu/gerar_cpu.py video --estilo acid --duracao 4 --fps 24 --largura 720 --altura 720 --saida out.mp4
```

Estilos: `synthwave` (sol/grade/estrelas), `acid` (16 steps 303 +
playhead + onda), `ink` (sumi-e), `poster` (arcos Bauhaus).
Opções: `--seed` (mesma seed = mesmo resultado), `--texto`,
`--largura/--altura`, `--duracao/--fps` no vídeo (H.264 yuv420p).

## Regras

- Sem GPU, sem rede, sem chave, sem modelo — offline total.
- Não substitui foto real: produto MiMi segue `imagem-python` + QC
 Regra nº 0. Isto é fundo/poster/loop/motion, não foto gerada.
- Novo estilo = função `estilo(w,h,t,rng,texto) -> Image` registrada
 em `STYLES`; animação vem de `t` (segundos), loop perfeito pede
 funções periódicas em `t`.
- Testado 14/12/2026: imagem 1080² ~0,5s CPU; vídeo 720² 3s
 H.264 válido (ffprobe), render ~14s nesta VM.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
