---
name: blender-mockup-perfume
display_name: Mockup 3D MiMi
description: Sub-skill do blender-3d — mockup 3D do perfume da MAISON de MiMi no padrão J'adore (pedra bege, fundo bege claro, luz suave da manhã, elementos das notas) para estudo de cena e renders de apoio a reels. O mockup 3D é cenário/apoio e NUNCA substitui a foto real do produto (Regra 0): o frasco da peça final é sempre a foto real, e toda peça passa pelo QC. Use quando o dono pedir um mockup 3D de um perfume ou um cenário J'adore em Blender.
---

# Mockup 3D do Perfume — MAISON de MiMi

> **Frasco 3D como produto APOSENTADO (o dono, 15/12/2026):** frasco modelado nunca é a peça final (rejeitado 4× como apenas "parecido"). Esta skill fica só para cenário/estudo de cena; o frasco da peça é sempre a foto real (Regra 0).

> Sub-skill de `blender-3d` (ler aquela skill antes). **Leia também:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e `~/workspace/qc/REGRAS.md`.
> **Limite inegociável (Regra 0): o mockup 3D NÃO substitui a foto real do produto.** O frasco 3D serve para estudar a cena (luz, sombra, posição) e para renders de apoio do cenário. Na peça final que vai ao Instagram, o frasco é SEMPRE a foto real anexada — integrada ao cenário com sombra de contato e reflexo coerentes. Um frasco modelado nunca é apresentado como se fosse o produto.

## 1. Quando usar

- o dono pede "um mockup 3D" de um perfume para ver a cena antes de fotografar.
- Precisa de um cenário J'adore em 3D (pedra, fundo, luz) para compor com a foto real num reel.
- Estudo de luz/sombra/posição para o ensaio fotográfico.

**Não usar** para gerar a imagem final do produto — isso é foto real + Python-first (`imagem-python`, `qc`).

## 2. A cena J'adore (receita)

Base: `blender-3d` §7 (luz de produto 3-point) + `blender-workflow-recipes` §8 (product shot/turntable).

| Elemento | Receita |
|---|---|
| Pedra | placa bege, bevel suave, displacement sutil, roughness ~0,8, albedo bege claro (não branco puro) |
| Fundo | cyclorama bege claro, sem horizonte visível; ou gradiente suave no world |
| Luz | key 45° lateral, 30–40° acima, área grande e suave; fill oposto a ⅓; rim atrás para a silhueta; sol da manhã suave (2–5°) ou HDRI de manhã 0,5–1,5 |
| Câmera | 85 mm, produto centrado, elevação 10–25°, DOF f/4 com foco no frasco |
| Notas ao lado | elementos das notas do perfume (ex.: pêra e jasmim no J'adore) — sutis, desfocados, nunca roubando o foco; **notas conferidas no catálogo**, nunca inventadas |
| Frasco (estudo) | modelo simples nas proporções reais do frasco (altura/largura do catálogo) — só para estudar a cena; nunca vai para a peça final |

- **Dados do perfume:** só de `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json` (nome, ml, notas, preço, estoque). Perfume sem estoque: sem preço em lugar nenhum. Sem marca designer. Sem "comenta X que eu te mando".
- **Cor:** o bege aqui é o padrão J'adore explícito (exceção à base azul #1A2E5A — ver BRAND-CONTEXT, atualização 05/12/2026). Fora do J'adore, a base é azul 60-30-10.
- **Texto:** nenhum texto no render 3D — o texto é composto depois, no builder (Regra 0).

## 3. Fluxo

1. **Brief:** qual perfume (do catálogo), qual cena (J'adore ou variação nova — conferir `postados`, padrão novo por peça).
2. **Cena:** montar pedra + fundo + luz + câmera pelo `blender-3d` §4–§7; frasco de estudo nas proporções reais.
3. **Look-dev:** turntable 120 frames, 85 mm, rig studio; checar materiais sob 2–3 HDRIs; view transform AgX ou Khronos PBR Neutral (um só por projeto).
4. **Render de apoio:** Cycles `product` (1024 spp, fundo transparente quando for compor com a foto real) ou `final` (512 spp); frames PNG primeiro, depois ffmpeg.
5. **Integração com a foto real:** compor o cenário renderizado com a foto real do produto (sombra de contato, reflexo, luz coerente) — nunca colar a foto por cima (Regra 2); se a integração não ficar coerente, o cenário 3D é descartado e usa-se a foto no próprio cenário.
6. **QA Blender:** `blender-asset-qa` (números + contact sheet) — ver `blender-3d` §10.
7. **QC MiMi:** a peça final passa pelo QC (`qc`) antes de ir ao dono; metadados MiMi com `qc_check.py --fix`.

## 4. O que reprova

- Frasco 3D apresentado como produto final (Regra 0).
- Foto colada sobre o render (Regra 2) — sem sombra de contato ou com luz incoerente.
- Notas erradas ou ausentes; ml/preço/estoque inventados.
- Fundo fora do padrão pedido; frasco de estudo com proporção errada.
- Movimento com balanço/tremor (Regra 4) no turntable ou na câmera.

## Ver também / Combina com

- [blender-3d](../blender-3d/SKILL.md) — a skill-mãe: organização da cena, materiais PBR, luz de produto, câmera, render e QA — ler antes de montar o mockup.
- [carrossel-perfume-v5](../carrossel-perfume-v5/SKILL.md) — a cena J'adore estudada no mockup é a mesma da capa do carrossel v5 (slide 1: frasco sobre pedra bege, pêra e jasmim, luz suave).
- [motion-design](../motion-design/SKILL.md) — a personalidade Premium e a Regra 4 que governam o turntable e a câmera do mockup (movimento contínuo, sem balanço/tremor).
- [qc](../qc/SKILL.md) — Regras 0–4: o frasco 3D nunca vai para a peça final, a foto real nunca é colada sobre o render, e a peça final passa pelo QC da marca.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — nome, ml, notas, preço e estoque do perfume do mockup; as notas ao lado da cena são as do catálogo, nunca inventadas.
- [foto-produto](../foto-produto/SKILL.md) — o mockup é o estudo de luz, sombra e posição para o ensaio fotográfico que esta skill planeja (tomadas, estilo da casa).

## Enriquecimento operacional (13/12/2026)

**Procedimento (estudo de cena, nunca produto final):**
1. Brief com perfume do catálogo e cena nomeada: J'adore explícito ou variação nova conferida em `postados` — padrão novo por peça.
2. Montar pedra/fundo/luz/câmera pela receita e pela skill-mãe; frasco de estudo só nas proporções reais, para luz/sombra/posição.
3. Notas ao lado são as do catálogo, sutis e desfocadas; nota ausente no catálogo não vira prop inventado.
4. Look-dev em turntable curto e render de apoio (fundo transparente quando for compor); frames antes de vídeo.
5. Integrar a foto real ao cenário com sombra de contato e reflexo coerentes; não integrou, descarta o cenário. QA Blender → QC MiMi → aprovação do dono.

**Exemplo da casa:** cena J'adore de referência — pedra bege, fundo bege claro, pêra e jasmim (notas do No.007 no catálogo), câmera 85mm — serve para estudar a capa do v5 antes de fotografar. O entregável que vai ao Instagram continua sendo a foto real; o mockup que "parece" o frasco já foi rejeitado 4x nessa função.

**Erros registrados a evitar:** mockup apresentado como foto do produto; bege do J'adore virando base de toda peça (fora dele, azul 60-30-10); texto no render; proporção do frasco de estudo errada ensinando luz errada; turntable com vai-e-vem/balanço; preço de esgotado ou grife designer na peça composta.

**Critério de aceite/QC:** cena coerente em luz/sombra, foto real integrada sem colagem, dados do catálogo, metadados MiMi e `qc_check.py` 0 falhas. Mockup bonito sem foto real é estudo interno, não post.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
