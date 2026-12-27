---
name: blender-3d
display_name: Blender 3D MiMi
description: Blender 5.2+/5.3 para a MAISON de MiMi — cenas 3D de apoio, cenários, iluminação de produto e renders para reels e mockups, consolidados das 28 skills Blender auditadas e liberadas em 09/12/2026. O 3D é cenário/apoio: o frasco real é sempre a base (Regra 0) e toda peça passa pelo QC. Use quando o dono pedir um cenário 3D, uma cena de produto em Blender, um turntable ou um render de apoio para reel. Para o mockup do perfume no padrão J'adore, use a sub-skill blender-mockup-perfume.
---

# Blender 3D — MAISON de MiMi

> **Leia primeiro:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` (regras 0–12) e `~/workspace/qc/REGRAS.md` (QC 0–4). Em conflito, valem as regras da marca.
> **Fonte:** 28 skills Blender 5.3 (blender-agent-skills, MIT), auditadas e liberadas em 09/12/2026, consolidadas aqui numa só skill principal. **Segurança (ressalva da auditoria): scripts Python rodam dentro do Blender — só rodar scripts deste repositório confiável; nunca baixar script de outro lugar.**

## 1. O que é (e o que NÃO é)

Blender aqui serve para **cenário e apoio de vídeo**: a pedra bege, a luz da manhã, a névoa, o turntable do cenário — tudo o que rodeia o produto. **O 3D NÃO substitui a foto real do produto (Regra 0):** o frasco que aparece na peça final é sempre a foto real (ou camadas recortadas dela); um modelo 3D de frasco nunca vai para a peça final como se fosse o produto. Se o dono pedir "o frasco em 3D", propor: cenário 3D + foto real integrada — e registrar a decisão dele.

**Use quando:** cenário 3D para reel (pedra, fundo, luz); turntable do cenário; estudo de luz/sombra antes de fotografar; render de apoio (fundo estendido, névoa, partículas) para compor com a foto real no ffmpeg/Remotion.

**Não use quando:** a peça é só foto + texto (isso é Python/Pillow + `qc`); a peça é stop motion (`stop-motion`); a peça é reel programático (`video-remotion`). Blender é pesado — só quando o 3D resolve algo que a foto não resolve.

## 2. Regras da marca aplicadas ao Blender

- **Regra 0:** nenhum frasco 3D inventado na peça final; nada de banco de imagem; o produto é a foto real anexada. O 3D constrói o **cenário**; a foto real é integrada a ele com luz, sombra e reflexo coerentes (nunca colagem — Regra 2).
- **Regra 1 (padrão J'adore):** o cenário de referência é frasco centralizado sobre pedra bege, fundo bege claro, luz suave, elementos das notas ao lado (ex.: pêra e jasmim no J'adore). Ver a sub-skill `blender-mockup-perfume` para o mockup nesse padrão.
- **Regra 2:** nunca colar a foto num fundo — nem no render 3D. A integração é feita com sombra de contato, reflexo e luz coerente; fundo desfocado da própria foto também é colagem.
- **Regra 4 (movimento):** câmera em movimento contínuo, numa direção só, sem balanço/tremor; deriva ≤ 32 px ou zoom ≤ 5% no filme todo; turntable em loop contínuo sem volta; velocidade 0.75x.
- **Cores:** base azul forte escuro #1A2E5A (60-30-10); bege só como secundária e no padrão J'adore explícito. Conferir `postados` antes de criar — padrão visual novo por peça.
- **Dados do perfume:** só do catálogo (`~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json`); sem preço se sem estoque; sem marca designer; sem "comenta X que eu te mando".
- **Metadados (Regra 3):** renders finais que vão para o Instagram passam por `qc_check.py --fix` (metadados MiMi, nunca de IA).
- **QC:** toda peça passa pelo QC antes de ir ao dono; rascunho espera aprovação dele.

## 3. Como executar (modelo de execução)

Blender 5.2 LTS ou mais novo (verificado em 5.3). Duas formas:

- **Headless (preferida — agente com shell):** `blender -b cena.blend --factory-startup --python-exit-code 1 -P script.py -- <args>` — ou pelo runner da fonte: `python <skills_dir>/blender-core/scripts/run_in_blender.py --blend in.blend <script.py> -- --objects Frasco --save out.blend`. Cada script da fonte expõe `run(**kw) -> dict` e imprime JSON compacto.
- **Ao vivo (blender-mcp `execute_blender_code`):** passos pequenos; cada chamada roda num namespace novo — reimportar em cada chamada. Não usar `read_factory_settings`; não apagar dados que não criou; salvar backup antes de edição destrutiva.

**Regras de API (5.x — tutoriais antigos quebram):**
- Data API em vez de operadores: `bpy.data`, `bmesh`, `mesh.attributes`, `foreach_get/set` com numpy. Operador só com `temp_override` e checando `{'FINISHED'}`.
- Nós por `type` (ex.: `n.type == "BSDF_PRINCIPLED"`), nunca por nome (nomes são localizados). Sockets pelo nome em inglês ou `identifier`.
- Enums: ler valores válidos em `bl_rna.properties[p].enum_items`; `render.engine` e `view_transform` sub-relatam — atribuir dentro de `try/except TypeError`.
- Mudanças 5.x: `action.fcurves` → channelbags; `scene.node_tree` → `scene.compositing_node_group`; `BLENDER_EEVEE_NEXT` → `BLENDER_EEVEE`; Boolean `FAST` → `FLOAT`; bone layers → bone collections; `bl_info` → extensions (`blender_manifest.toml`).
- Escala: 1 unidade = 1 m; aplicar rotação/escala antes de bevel, modifiers, rig, física e export. Caminhos relativos `//texturas/x.png` resolvem a partir do .blend; salvar explicitamente.
- **Só rodar scripts do repositório auditado** (ressalva da auditoria). Nunca baixar script de outro lugar.

**Primeira chamada da sessão:** `scripts/env_report.py` (versão, motores, GPU, add-ons, unidades, color management).

## 4. Cena — organização

- Uma coleção por ativo; nomear explicitamente (nunca confiar em "Cube.001"); convenção `SM_` (mesh), `SK_` (skeleton), `T_` (textura), `M_` (material).
- Origens no lugar certo; linking/appending com library overrides quando o ativo vem de outro .blend; asset libraries com catálogo.
- Higiene: limpar órfãos e caminhos quebrados antes de entregar.

## 5. Modelagem do cenário (hard-surface)

- Fluxo blockout → detalhe; pilha de modifiers não-destrutiva (Mirror, Boolean Exact/Manifold, Bevel, Weighted Normal, Smooth by Angle).
- Regras da pilha: aplicar escala antes de bevel; bevel antes de boolean quando possível; mid-poly para cenário (não precisa de high→low salvo pedido).
- Topologia: quads onde deforma; n-gons só em plano; normais consistentes (Weighted Normal).
- Para a MiMi o cenário é simples: pedra (bevel suave + displacement sutil), placa, fundo cyclorama. Nada de personagem, roupa, cabelo ou rig — essas skills da fonte (rigging, clothing, hair, facial) **não se aplicam** à MiMi e ficaram fora desta consolidação.

## 6. Materiais PBR (o que faz o render não parecer "CG")

- Principled BSDF; albedo medido (pedra bege ~0,5–0,7 de refletância, nunca branco puro); metalness 0 para pedra/vidro fosco, 1 só para metal real; roughness coerente (vidro ~0,05–0,15; pedra ~0,8).
- Espaços de cor: textura de cor = sRGB; normal/roughness/AO = Non-Color. Normal DirectX vs OpenGL conforme o destino.
- Vidro do frasco (só para estudo de luz — nunca como produto final): transmission com bounces 8–12, Thin Wall para janela/vidro fino.
- View transform: **AgX** (padrão, fotográfico) ou **Khronos PBR Neutral** (para julgar albedo fiel — produto/e-commerce). Decidir um por projeto e manter.
- Textura procedural → assar em textura antes de exportar.

## 7. Luz e câmera — o padrão MiMi

**Receita de luz de produto (3-point):** key a 45° de lado, 30–40° acima; fill oposto a ⅓ da potência, mais baixo; rim atrás para a silhueta. Luzes de área grandes e suaves (tamanho ≈ objeto), fundo cinza neutro no look-dev, depois o fundo da marca.

- **Produto reflexivo (vidro/metal):** moldar os reflexos, não a iluminação — softboxes grandes refletidos na superfície + gradiente preto/branco no ambiente.
- **Luz da manhã MiMi:** sol suave (ângulo 2–5°) + céu (`ShaderNodeTexSky`, `MULTIPLE_SCATTERING`) ou HDRI CC0 (Poly Haven) de manhã, força 0,5–1,5. Unidades físicas: point/spot/area em Watts (lâmpada 60 W ≈ 40–60 W); sol em W/m² (usar 3–10 com AgX).
- **Câmera:** **85–135 mm para produto** (sem distorção); 50 mm natural; 24–35 mm só para ambiente. Enquadramento: produto centrado simétrico, elevação 10–25°, regra dos terços no resto. DOF f/2.8–5.6 com `focus_object` no frasco. Clip start/end justos ao redor do assunto.
- **Turntable:** orbitar a **câmera** (não o ativo — girar o ativo muda transforms e dados de animação); 24–30 fps, 120–240 frames, loop sem costura. Script da fonte: `turntable.py -- --objects Hero --rig studio --backdrop --frames 120 --lens 85`.
- **Sombra de contato:** tem que existir onde os objetos tocam — nada flutuando (`blender-asset-qa` `ground_z`).

## 8. Animação (só o que a MiMi usa)

- Keyframes com F-curves e easing suave; movimento contínuo numa direção só (Regra 4); NLA para repetir um ciclo (ex.: pétala caindo em loop).
- **Não usar:** mocap/BVH, retarget Mixamo, root motion, rig de personagem — fora do escopo MiMi.
- Simulação só se pedida: pano/névoa/partícula leve para ambiente (pétalas flutuando, poeira na luz) — solver simples, assar antes de renderizar.

## 9. Render

| Motor | Uso MiMi |
|---|---|
| **Cycles** | final de produto/cenário, vidro, SSS — path tracer, GPU, adaptive sampling + denoise |
| **EEVEE** | look-dev rápido, preview, motion graphics — precisa de GPU mesmo headless |
| **Workbench** | playblast e revisão de argila (QA) |

- Presets da fonte (`render_batch.py`): `preview` (Cycles 64 spp, 50% res), `final` (512 spp), `product` (1024 spp, fundo transparente).
- Alavancas de qualidade (ordem de impacto): adaptive sampling (threshold 0,01 final) + denoise (OIDN com albedo+normal) → light paths (produto: total 12, glossy 4, transmission 8–12; clamp indirect 5–10 contra fireflies) → menos luzes, maiores.
- **Saída:** renderizar **frames primeiro (PNG/EXR)** e depois codificar com ffmpeg — um crash no meio do MP4 perde tudo. MP4 direto só para preview. Transparente: `film_transparent=True` + PNG/EXR.
- CLI: `blender -b cena.blend -E CYCLES -o //out/frame_#### -F PNG -s 1 -e 120 -a`.
- Compositor 5.0+: `scene.compositing_node_group` (não há mais nó Composite); 5.3 tem pilha de efeitos (`scene.compositor_effects`).

## 10. QA antes de dizer "pronto" (obrigatório)

1. Números, não adjetivos: tris, objetos, materiais, dimensões e arquivos escritos.
2. Geometria mudou → rodar `blender-asset-qa` `qa_check.py` (z-fighting, partes flutuantes, normais invertidas, não-manifold, escala não aplicada, UV).
3. Olhar o render: contact sheet multi-ângulo (`review_shots.py`) ou `look` no MCP.
4. Re-ler a própria saída: confirmar que os arquivos exportados existem e têm tamanho > 0.
5. **QC MiMi:** a peça final (imagem/vídeo) passa pelo QC da MiMi (`qc`) — o QA do Blender não substitui o QC da marca.

## 11. Roteiro das skills-fonte (para aprofundar quando precisar)

| Tarefa | Skill-fonte |
|---|---|
| Cena, unidades, coleções, naming, linking | blender-scene-setup |
| Hard-surface, bevels, booleans, normais | blender-hardsurface-modeling |
| Materiais PBR, espaços de cor | blender-pbr-materials |
| Luz, HDRI, câmera, turntable | blender-lighting-lookdev |
| Render Cycles/EEVEE, compositor | blender-rendering |
| Keyframes, NLA, loops | blender-animation |
| Desgaste, poeira, decals | blender-texturing |
| Assar mapas (normal, AO) | blender-texture-baking |
| Geometry Nodes, procedural | blender-geometry-nodes |
| Lote/headless, conversão | blender-pipeline-automation |
| Revisão obrigatória do ativo | blender-asset-qa |
| Playbooks ponta a ponta (product shot/turntable) | blender-workflow-recipes |
| Exportar para outro motor | blender-export-pipelines |

## 12. O que ficou de fora da fonte (e por quê)

- **Personagem:** rigging (Rigify), facial/shapekeys/ARKit, roupa, cabelo, sculpt, retopologia — a MiMi não tem personagem 3D; a Fabiana é pessoa real, fotografada.
- **Jogos:** otimização para engine, LODs, budgets, export Roblox/Unity/Unreal/Godot — fora do escopo (a entrega MiMi é imagem/vídeo para Instagram).
- **Ambientes de jogo, clima (chuva/neve), time-of-day, NPR/toon, add-ons:** só entram se um pedido específico justificar; o cenário MiMi é estúdio de produto.
- **Vídeo no VSE / motion tracking:** a edição MiMi é ffmpeg/Remotion/stop-motion, não o VSE do Blender.
- **Scripts de terceiros:** nunca baixar script Blender de outro lugar (ressalva da auditoria) — só os scripts do repositório auditado.

## Ver também / Combina com

- [blender-mockup-perfume](../blender-mockup-perfume/SKILL.md) — a sub-skill do mockup J'adore (pedra bege, luz da manhã, notas ao lado): a cena de produto pronta para estudar antes de fotografar.
- [motion-design](../motion-design/SKILL.md) — a personalidade Premium e a Regra 4 que governam a câmera e o turntable (movimento contínuo, numa direção só, sem balanço/tremor).
- [qc](../qc/SKILL.md) — Regras 0–4 por cima de tudo: nenhum frasco 3D inventado na peça final, nunca colagem, metadados MiMi, e o QA do Blender não substitui o QC da marca.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — os dados do perfume (nome, ml, notas, preço, estoque) usados na cena; sem estoque, sem preço em lugar nenhum.
- [foto-produto](../foto-produto/SKILL.md) — o estudo de luz, sombra e posição feito no Blender alimenta o ensaio fotográfico que esta skill planeja (tomadas, estilo da casa).
- [video-remotion](../video-remotion/SKILL.md) — destino dos renders de apoio (fundo estendido, névoa, partículas), que compõem com a foto real no reel programático.
- [stop-motion](../stop-motion/SKILL.md) — a outra rota de filme a partir da foto real; usar quando a peça é stop motion, não cenário 3D.

## Enriquecimento operacional (13/12/2026)

**Procedimento (3D só quando resolve o que a foto não resolve):**
1. Justificar o 3D: cenário, luz, turntable do cenário ou render de apoio — se é foto + texto, é Python/Pillow, não Blender.
2. Primeira chamada da sessão: relatório de ambiente (versão, motores, GPU); só scripts do repositório auditado, headless preferido, backup antes de edição destrutiva.
3. Cena organizada (coleções e nomes explícitos, escala aplicada), materiais PBR medidos e um view transform por projeto (AgX ou Khronos PBR Neutral).
4. Luz de produto 3-point e câmera 85–135mm; sombra de contato onde toca; movimento contínuo numa direção, sem balanço/tremor (Regra nº 4), 0.75x no filme.
5. Render em frames PNG/EXR antes de codificar; QA do ativo (números + contact sheet) e depois QC da MiMi na peça final com a foto real integrada.

**Exemplo da casa:** o limite aprendido com o J'adore — modelo 3D "parecido" rejeitado 4x como produto. O uso certo é o cenário (pedra bege, luz da manhã, névoa) recebendo a foto real do No.007 integrada; se a integração não ficar coerente, descarta o cenário e usa a foto no próprio cenário.

**Erros registrados a evitar:** frasco 3D apresentado como produto (Regra nº 0); foto colada sobre render sem sombra/reflexo (Regra nº 2); script baixado de fora do repo auditado; tutoriais antigos de API 4.x quebrando na 5.x; MP4 direto perdendo tudo num crash; QA do Blender tratado como se fosse o QC da marca.

**Critério de aceite/QC:** arquivos existem e têm tamanho > 0, QA geométrico limpo, render olhado em contact sheet e peça final aprovada no QC com metadados MiMi. Sem foto real integrada, não há peça — há estudo.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
