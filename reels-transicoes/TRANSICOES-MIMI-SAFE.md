# Transições MiMi-safe — gl-transitions (curadoria)

Fonte: clone local de https://github.com/gl-transitions/gl-transitions (v3.5.0, licença MIT; 1 exceção BSD, ver abaixo) em `~/workspace/tools/reels-mimi/gl-transitions/`. Catálogo com descrições e tags lido dos cabeçalhos dos arquivos `transitions/*.glsl` do clone (447 transições no total). Relatório da pesquisa: `~/workspace/tools/reels-mimi/pesquisa-transicoes-2026-12-03.md`.

## Como usar

- **Rotação do `gerar_reel.py`**: usa só os nomes desta lista. Transições GLSL vão pelo `--gl` ou `--transicoes` com o nome do port no xfade-easing (coluna "Port xfade-easing"); no máximo **1 GLSL por reel** (lenta, ~2s por frame de transição); as built-ins do ffmpeg com easing são rápidas.
- **Critério MiMi-safe**: suave e unidirecional, com easing. O reel v2 aprovado (FADE → GL_CROSSWARP → CIRCLEOPEN) prova que movimento lateral unidirecional com easing passa; o que reprova é oscilação e inversão de direção. **Nunca usar nada da lista de vetados.**
- **Duração**: transições curtas, **0,5–0,8 s** (velocidade padrão dos vídeos é 0.75x — transição longa arrasta o reel).
- **Descrição**: texto original do catálogo (inglês), com as tags do autor. Nomes são PascalCase e case-sensitive.
- **Crédito**: ao publicar um reel com transição GLSL, o autor/licença do shader vai no roteiro. Quase todas MIT; exceção: `InvertedPageCurl` é **BSD 3-Clause**.

## Fades/dissolves

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| Fade | A linear crossfade between the two images | fade, blend | — só GLSL, precisa portar |
| FadeColor | A fade through a solid color, black by default | fade, color | NATIVE — sem port (o script recusa) |
| FadeGrayscale | A crossfade through grayscale | fade, grayscale, color | — só GLSL, precisa portar |
| FilmDissolve | A cross-dissolve blended in linear light, as light adds up on film: the frame keeps its brightness all the way through and the highlights of each image shine through the other | dissolve, fade, blend, light | — só GLSL, precisa portar |
| MultiplyBlend | A crossfade through the multiplied blend of both images | blend, fade | — só GLSL, precisa portar |
| ColorPhase | A crossfade in which each color channel changes at a different time | fade, color | — só GLSL, precisa portar |
| HsvFade | A crossfade through the HSV color space that cycles through hues | fade, color, hue | — só GLSL, precisa portar |
| FlashFade | A crossfade that brightens toward a color in the middle | fade, color, flash | — só GLSL, precisa portar |
| Overexposure | A crossfade through a washed-out, overexposed white | flash, light, fade | — só GLSL, precisa portar |
| PhotoDevelop | The outgoing image washes out to a blank cream card, then the incoming image develops on it like an instant photo: shadows first, faint and tinted, then its contrast and colors come up and it settles | fade, color, photo, retro | — só GLSL, precisa portar |

## Blur/glow

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| CrossZoom | A crossfade through a strong zoom blur | zoom, blur, blend | NATIVE — sem port (o script recusa) |
| DefocusBlur | A crossfade through an out-of-focus blur | blur, blend | — só GLSL, precisa portar |
| BokehDissolve | The image falls out of focus like a camera lens, its highlights swelling into large bright bokeh discs, and the incoming image sharpens back out of its own bokeh | blur, bokeh, lens, dissolve, light | — só GLSL, precisa portar |
| BloomDissolve | The highlights of the outgoing image blow out into a soft, wide glow that floods the frame; under it the incoming image takes over, then the glow subsides back into its highlights while the image stays sharp | light, glow, bloom, dissolve | — só GLSL, precisa portar |
| GlowDissolve | The incoming image spreads over the outgoing one with a hot, glowing edge | dissolve, burn, glow | — só GLSL, precisa portar |
| Dreamy | A crossfade with a gentle wavy distortion | wave, blend | GL_DREAMY |

## Wipes suaves

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| DirectionalWipe | A straight wipe in any direction, diagonal and soft-edged by default; a smoothness of 0 gives a hard edge | wipe, directional | — só GLSL, precisa portar |
| DirectionalEased | Like Directional, with an eased movement | slide, push, directional | — só GLSL, precisa portar |
| DirectionalWarp | A diagonal wipe with a warped, smeared edge | wipe, warp, directional | GL_DIRECTIONALWARP |
| CurvedWipe | The outgoing image is pulled away by its middle: the wipe edge bulges into a smooth curve that leads the way, then flattens as it reaches the far side | wipe, curve, directional, shadow | — só GLSL, precisa portar |
| BrushWipe | A few broad brush strokes sweep across the frame in turn, back and forth, painting in the incoming image with streaky bristle edges and dry, ragged ends | wipe, paint, brush, organic | — só GLSL, precisa portar |
| Wind | A ragged left-to-right wipe, as if the image was blown away by the wind | wipe, horizontal, noise | — só GLSL, precisa portar |
| ClockWipe | A wipe that sweeps around the center from a starting angle | wipe, radial, clock | — só GLSL, precisa portar |
| RadialWipe | A radial wipe that sweeps around the center like a clock hand | wipe, radial, clock | — só GLSL, precisa portar |
| LightWipe | A band of intense light sweeps across the frame like a glint on glass, blooming the highlights of both images, and leaves the incoming image behind it | wipe, light, glow, glint | — só GLSL, precisa portar |
| DiamondWipe | A soft-edged diamond grows from the center to reveal the incoming image | shape, wipe, iris | — só GLSL, precisa portar |
| ApertureWipe | A camera aperture opens its turning blades to reveal the incoming image | shape, wipe, iris, rotate | — só GLSL, precisa portar |

## Formas

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| CircleOpen | A soft-edged circle opens from the center to reveal the incoming image | circle, iris, wipe | — só GLSL, precisa portar |
| CircleIris | The outgoing image closes into a circle over a background color, then the incoming one opens from it | circle, iris, shape | — só GLSL, precisa portar |
| RectangleCover | A rectangle grows from the center to cover the outgoing image, then shrinks to reveal the incoming one | box, shape, iris | — só GLSL, precisa portar |
| RectangleIris | The outgoing image shrinks into a small rectangle over a background color, then the incoming one grows from it | box, iris, zoom | — só GLSL, precisa portar |
| HorizontalOpen | The incoming image opens from a line in the middle toward the top and bottom edges | wipe, split | — só GLSL, precisa portar |
| HorizontalClose | The incoming image closes in from the top and bottom edges toward the middle | wipe, split | — só GLSL, precisa portar |
| VerticalOpen | The incoming image opens from a line in the middle toward the left and right edges | wipe, split | — só GLSL, precisa portar |
| VerticalClose | The incoming image closes in from the left and right edges toward the middle | wipe, split | — só GLSL, precisa portar |
| StarWipe | A growing star reveals the incoming image | wipe, shape, star | GL_STARWIPE |
| HeartWipe | A heart grows from the center with a little heartbeat to reveal the incoming image | shape, wipe, heart | — só GLSL, precisa portar |
| FlowerWipe | A flower shape with several petals grows to reveal the incoming image | shape, wipe, polar | — só GLSL, precisa portar |

## Zoom

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| SimpleZoom | Zooms into the outgoing image, then fades to the incoming one | zoom, fade | — só GLSL, precisa portar |
| SimpleZoomOut | The incoming image zooms out into place while fading in | zoom, fade | — só GLSL, precisa portar |
| ZoomInOut | Zooms into the outgoing image until it blurs into a flat color, then out to the incoming one | zoom, blur | — só GLSL, precisa portar |
| ZoomWipeLeft | Zooms into the outgoing image, then the incoming one wipes in from right to left | zoom, wipe, horizontal | — só GLSL, precisa portar |
| ZoomWipeRight | Zooms into the outgoing image, then the incoming one wipes in from left to right | zoom, wipe, horizontal | — só GLSL, precisa portar |
| CrossWarp | The outgoing image zooms in while the incoming one zooms out into place, sweeping from right to left | warp, zoom, horizontal | GL_CROSSWARP |

## 3D/papel

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| Cube | The two images are faces of a box that turns a quarter turn in perspective, the outgoing face darkening as it turns away, above a reflective floor | 3d, cube, rotate, reflection | GL_CUBE |
| Doorway | The outgoing image opens like double doors swinging toward the viewer, as the incoming one comes forward from the dark room behind, with a floor reflection | doors, 3d, reflection | GL_DOORWAY |
| BookFlip | The right half of the outgoing image is a book page that turns over from right to left on the spine at the middle of the frame, curling near its free edge, its back bringing the left half of the incoming image | page, flip, 3d | GL_BOOKFLIP |
| InvertedPageCurl | The outgoing image curls away like a page, revealing the incoming one | page, curl, 3d | GL_INVERTEDPAGECURL |
| Fold | The incoming image unfolds from the left while the outgoing one folds away to the right | fold, slide, horizontal | — só GLSL, precisa portar |
| Accordion | The outgoing image folds up like a pleated paper toward one side while the incoming one unfolds out of the other, both in 3D with lit and shadowed pleats | fold, 3d, slide, stripes | — só GLSL, precisa portar |
| Curtains | The outgoing image parts in the middle like stage curtains, gathering into shaded folds as it is pulled to the sides | split, horizontal, fold, 3d | — só GLSL, precisa portar |
| Crumple | The outgoing image crumples into a creased paper ball, shaded along its folds, which is then tossed away to reveal the incoming image | paper, 3d, shrink, shadow | — só GLSL, precisa portar |
| PaperTear | The outgoing image tears in two along a ragged line, and the halves are pulled apart to reveal the incoming one | split, horizontal, shadow | — só GLSL, precisa portar |
| Gallery | The camera pulls back from the outgoing image to show it as a slide hanging in a row on a wall in perspective, the row glides along as each slide turns away from the center, and the camera moves back in on the incoming slide until it fills the frame | 3d, perspective, gallery, slide, reflection, directional | — só GLSL, precisa portar |

## Textura/orgânico

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| InkBleed | The incoming image spreads over the outgoing one like drops of ink in water, blooming from a few points with curling, wispy edges and a darker rim, until it fills the frame | ink, organic, fluid, noise | — só GLSL, precisa portar |
| WaterDrop | A drop falls into the image like into still water: round ripples spread out from where it hits, bending the image with glints on their slopes, the incoming image shows up inside the leading ripple, and the water calms down | ripple, water, refraction, circle | GL_WATERDROP |
| Ripple | Ripples spread from the center while crossfading | ripple, wave, blend | GL_RIPPLE |
| SmokeDissolve | Billowing smoke drifts in across the outgoing image, with lit tops, darker folds and wispy edges, and thickens until it covers the frame; as it thins out and drifts away, the incoming image shows through | smoke, fog, organic, noise, cover | — só GLSL, precisa portar |
| Disintegrate | The outgoing image crumbles into fine dust from one side, its grains blown away by the wind and fading out, revealing the incoming image underneath | particles, dust, wind, directional | — só GLSL, precisa portar |
| CellDissolve | Irregular cells, like cracked mud or soap foam, switch to the incoming image one by one, with an optional bright border glowing along the cracks between them | dissolve, cells, voronoi, random | — só GLSL, precisa portar |
| PerlinDissolve | The incoming image appears through blobs of Perlin noise | noise, dissolve | — só GLSL, precisa portar |
| RandomSquares | The incoming image appears in random squares | squares, grid, dissolve | GL_RANDOMSQUARES |
| SquaresWipe | Squares grow along a diagonal sweep to reveal the incoming image | squares, grid, wipe, directional | — só GLSL, precisa portar |
| WindowBlinds | A crossfade through horizontal window blinds | blinds, stripes, blend | GL_WINDOWBLINDS |
| WindowSlices | The incoming image appears through vertical slices that widen | slices, stripes, wipe | — só GLSL, precisa portar |
| GridFlip | The image splits into a grid of cards that lift apart and turn over in perspective one after another, each one showing its part of the incoming image on its back | grid, tiles, flip, 3d | NATIVE — sem port (o script recusa) |

## Luz

| Transição | Descrição (catálogo) | Tags | Port xfade-easing |
|---|---|---|---|
| LensFlare | A bright light sweeps across the frame and flares the lens: a long thin horizontal streak, a glowing core and a trail of colored ghost reflections; at its peak the incoming image spreads out from the light under its glare | light, flare, glow, streak | — só GLSL, precisa portar |
| LightRays | Shafts of light burst from the highlights of the outgoing image and stream outward from a slowly drifting center; at their peak the incoming image takes over and its own rays shrink back into its highlights | light, glow, rays, radial | — só GLSL, precisa portar |
| LightStreaks | The highlights of the outgoing image flare into long horizontal (or vertical) lens streaks while it smears with motion blur; at the peak the incoming image takes over and its streaks shrink back into its highlights as it sharpens | light, flare, motion-blur, glow | — só GLSL, precisa portar |
| EdgeGlow | Both images fade through black with their edges glowing | edges, fade | — só GLSL, precisa portar |
| Snapshot | A camera flash freezes the outgoing image into a printed photo with a white border, which shrinks, tilts and drops out of the frame, revealing the incoming image behind it | photo, flash, scale, rotate, fall, shadow | — só GLSL, precisa portar |

Total na lista: **71 transições** (12 com port pronto no xfade-easing, usáveis hoje no `gerar_reel.py` — 3 das 15 listadas como port são `NATIVE`, sem port; o resto só como GLSL, precisa portar antes de usar).

## Nomes da pesquisa que não existem no clone v3.5.0

- `WipeLeft`, `WipeRight`, `WipeUp`, `WipeDown`: não existem mais como arquivos separados (renomeados/removidos na v2). Usar `DirectionalWipe` ou `DirectionalEased` no lugar.
- `ScaleIn`: não existe no clone. Usar `SimpleZoom` ou `ZoomInOut`.
- `BlockDissolve`: não existe no clone. Usar `CellDissolve` ou `RandomSquares`.
- `LinearBlur` e `MosaicBlend`: o arquivo `.glsl` não está no clone v3.5.0, mas o **port existe** no xfade-easing (`GL_LINEARBLUR`, `GL_MOSAIC`) — usáveis hoje; a fonte GLSL original veio de versão anterior da coleção.

## Vetar sempre (não entram na rotação)

Tudo que treme, balança, gira ou dá glitch — todos os 24 nomes abaixo existem no clone e estão proibidos por decisão do Elton (03/12/2026: sem balanço nem tremor em vídeo):

| Transição | Por que veta |
|---|---|
| CameraShake | treme a câmera |
| WhipPan | giro rápido lateral |
| WhipSpin | giro rápido |
| WhipTilt | giro rápido vertical |
| Bounce | quica (elastic) |
| HeatHaze | ondula/tremula |
| GlitchBands | glitch |
| GlitchDisplace | glitch |
| GlitchFlicker | glitch + flicker |
| GlitchMemories | glitch |
| StripDatamoshGlitch | glitch/datamosh |
| VhsTracking | VHS (tracking) |
| TvRoll | TV rolando |
| TvStatic | TV estática |
| TvLostSignal | TV sem sinal |
| CrazyParametricFun | gira/caótico |
| FlyEye | gira |
| Hologram | flicker holográfico |
| FilmStrip | treme/rolo de filme |
| LissajousTiles | gira |
| DreamyZoom | gira (zoom com rotação) |
| PopIn | elastic/bounce |
| Vortex | gira/redemoinho |
| Swirl | gira — já usado no passado; só volta se o Elton aprovar de novo |

## Já usadas e aprovadas

- `CrossWarp` (GL_CROSSWARP) — reel v2 do Chance, aprovado pelo Elton em 03/12/2026 ("Esse sim ficou bom").
- `Cube` (GL_CUBE) e `Ripple` (GL_RIPPLE) — usadas em testes anteriores da MiMi.

## Testadas em 03/12 (reels v5–v13 do Chance, 14,2s, 0.75x)

Vereditos conferidos quadro a quadro (meio de cada transição + cenas). Limpas entram na rotação; reprovadas ficam fora.

**Limpas:** `Dreamy` (GL_DREAMY — ondulação suave), `StarWipe` (GL_STARWIPE), `BookFlip` (GL_BOOKFLIP — a página dobra o texto no vinco), `InvertedPageCurl` (GL_INVERTEDPAGECURL), `WindowBlinds` (GL_WINDOWBLINDS — persiana listra o frasco no meio), `WipeLeft`, `Dissolve`, `DiagTL`, `HLSlice` (fatias verticais ordenadas), `CoverLeft`, `RevealLeft`, `VertOpen`.

**Com ressalva (passam, ver o quadro):** `HLSlice` e `WindowBlinds` fatiam/listram o frasco no meio, mas ele continua reconhecível; `BookFlip` dobra o texto no vinco.

**Reprovadas (fora da rotação):** `Doorway` (GL_DOORWAY — a tela fica quase toda preta no meio), `WaterDrop` (GL_WATERDROP — as ondulações dobram frasco e texto), `RandomSquares` (GL_RANDOMSQUARES — colcha de retalhos, frasco fatiado em blocos), `LinearBlur` (GL_LINEARBLUR — tudo desfocado no meio, frasco vira mancha), `Pixelize` (vira mosaico de pixels, frasco irreconhecível), `SqueezeH` (espreme o frasco, distorce a forma).

**Não testáveis via `gerar_reel.py` (sem port — entrada `NATIVE` no arquivo de expressões):** `FadeColor` (GL_FADECOLOR), `CrossZoom` (GL_CROSSZOOM), `GridFlip` (GL_GRIDFLIP), `HBlur`. **Corrigido 03/12:** o script agora recusa esses nomes com erro claro ("transições sem expressão portada") em vez de falhar no ffmpeg.
