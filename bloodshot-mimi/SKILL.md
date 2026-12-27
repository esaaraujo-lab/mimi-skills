---
name: bloodshot-mimi
display_name: Bloodshot MiMi
description: Motor de filme code-first testado testado 27/12/2026 na VM Linux CPU — estúdio de filme code-first para motion/kinetic type/compositing/som com foto real integrada. Use para reels verticais curtos da MAISON de MiMi quando motion determinístico e QA por frame valerem o render lento. Nunca modelar frasco 3D como produto.
---

# Bloodshot — MAISON de MiMi

> Regras da marca e QC único valem acima: foto real do catálogo integrada, texto só em cima com contraste, sem preço/grife em tela/fala, zoom 100% antes de aprovar. Frasco modelado = "parecido", reprovado.

## Estado provado (27/12/2026)
- Clone `~/workspace/tools/bloodshot/` HEAD auditado, MIT, v0.1.0 early sem compatibilidade antes do 1.0, Blood 0.0.23 pinado com SHA-256.
- Dependências instaladas: mesa-vulkan-drivers (llvmpipe CPU), vulkan-tools, glslang-tools, libshaderc-dev, libvulkan-dev, libexif-dev, libglu1-mesa-dev, libxkbcommon-dev, fontes Noto/DejaVu/Liberation (apt); wgpu-native v29.0.1.1 em `~/.local/opt/wgpu-29`; FFmpeg shared BtbN em `~/.local/opt/ffmpeg-btbn` (headers/libs, apt só tem 6.1 e o Bloodshot pede 8+).
- `glslc` não vem no apt Ubuntu (só libshaderc); não foi necessário no teste 2D.
- Exemplo `copper_relay`: verify CLEAN 150 frames. Build ~2,5-4 min por filme nesta VM (RAM apertada); render 1080x1920 30fps ~1 fps em llvmpipe (150 frames = 148 s). Path tracing 3D não testado, seria muito mais lento.
- Filme MiMi provado: `src/examples/flagship/mimi_jadore.blood`, foto real bc-007 full-bleed zoom suave 1,00→1,07, título/notas em cima, ticks no beat. Saída em `~/workspace/qc/gerados/bloodshot-teste-27-12/`.

## Como rodar
```sh
cd ~/workspace/tools/bloodshot
export BLOOD_CC=$PWD/target/cc-ffmpeg
export LD_LIBRARY_PATH=$HOME/.local/opt/ffmpeg-btbn/lib:$HOME/.local/opt/wgpu-29/lib
./scripts/bloodshot verify <filme>
./scripts/bloodshot render <filme> target/<filme>.mp4
```
- `target/cc-ffmpeg` é wrapper nosso: Blood limpa CPATH, então -I/-L/-rpath do FFmpeg precisam ir direto no clang, separados compile/link (rpath em compile = erro -Werror).
- Filme novo: copiar um exemplo para `src/examples/flagship/<nome>.blood`, namespace `bloodshot.<nome>`. Vertical: CanvasSpec 1080x1920, stage 540x960 pt, fps 30.
- Foto real: `Scene.images: [ImageSpec { slot: 1u32, path: "assets/mimi/<foto>.png" }]` + `stage.image(1u32, rect, 1.0)` dentro de `bleed_begin/end` se o zoom passar da borda.
- Verify pega contraste WCAG e pop-in: subtítulo dourado claro reprova (3,4 < 4,5), escurecer; elemento que nasce com largura 0 vira pop-in, começar com 2 pt.

## Limites honestos
- Render lento CPU: peça curta (5 s) leva ~2,5 min só de render + build. Para grade diária, Python/ffmpeg continua mais rápido; Bloodshot vale para motion/kinetic type/som no mesmo beat grid e QA determinístico.
- v0.1 sem compatibilidade: filme pode quebrar em update. Não virar dependência de produção sem o dono aprovar o visual.
- Som sintetizado (ticks/riser) não substitui narração guia nem sons da casa `qc/sons-mimi/`.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
