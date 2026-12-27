---
name: master-criacao-imagem
description: Sub-master do ramo criação de imagem da MAISON de MiMi — mapa ramificado de rotas, tipos de peça e vídeo; ler primeiro ao criar qualquer imagem.
---

# SUB-MASTER — Criação de Imagem — MAISON de MiMi

**Mapa ramificado do ramo de criação de imagem. Leia este arquivo primeiro quando for criar qualquer imagem; depois, só a sub-skill do que vai fazer. Ninguém lê o arquivo inteiro.**

- Criado em 05/12/2026, a pedido do dono (ramificação do master).
- Regra de manutenção: quando uma técnica/rota nova nascer, acrescente 1 linha aqui.
- Fonte única das regras: `mimi-criativos/BRAND-CONTEXT.md` + `qc` — este sub-master só aponta.

## Como usar

1. **Qual é a foto-modelo?** Sem foto real aprovada no QC, parar e avisar (Regra nº 0).
2. **Qual é a rota?** Python primeiro (`imagem-python`); IA só por pedido do dono (`imagem-ia`).
3. **Qual é a peça?** Achar o tipo abaixo e ler só a skill dele.
4. **Antes de entregar:** `qc` (0 falhas) + `postados` (não repetir) + `sistema-cores-60-30-10` (paleta).

## Árvore

### 0 — Fundação do ramo

- **qc** — `custom-skills/qc/SKILL.md` — Regras 0–4, `qc_check.py`, metadados MiMi. Usar: antes de entregar qualquer peça.
- **legendas-instagram** — `custom-skills/legendas-instagram/SKILL.md` — texto legível (tamanhos mínimos, fontes, contraste, posição). Usar: qualquer texto sobre quadro/vídeo.
- **sistema-cores-60-30-10** — `custom-skills/sistema-cores-60-30-10/SKILL.md` — fundo azul #1A2E5A + banco de 12 paletas. Usar: para pintar qualquer peça.
- **prompts-mimi** — `custom-skills/prompts-mimi/SKILL.md` — escrever/revisar prompts (imagem e vídeo). Usar: antes de qualquer geração por IA. Só escreve prompts — não gera nada.
- **marca-mimi** — `custom-skills/marca-mimi/SKILL.md` — logo oficial e regras de uso. Usar: quando a peça leva o logo.
- **ganchos-virais** — `custom-skills/ganchos-virais/SKILL.md` — banco de 33 ganchos com prova (1 por peça, sem repetir). Usar: escolher o gancho da capa/quadro.

### 1 — Rotas de geração (como a imagem nasce)

- **imagem-python** — `custom-skills/imagem-python/SKILL.md` — **rota padrão**: Python/Pillow a partir da foto real (montagem, fundo estendido, texto composto, recorte de camadas). Usar: para montar qualquer peça.
- **foto-produto** — `custom-skills/foto-produto/SKILL.md` — fotos de produto a partir da foto real: lista de tomadas por slot, curadoria de referências, checagem de fidelidade, veredito manter/talvez/rejeitar; sem GooseWorks/Fal. Usar: foto de produto nova sem ensaio.
- **busca-imagens-banco** — `custom-skills/busca-imagens-banco/SKILL.md` — busca em bancos de imagens por semelhança e por marca/perfume (Openverse/Wikimedia sem chave, Pexels/Pixabay/Unsplash com chave própria, image-search p/ referência): fundo, prop, textura, ingrediente da nota, foto de estudo. Usar: cena/fundo novo além das fotos do site; foto de banco nunca substitui o frasco (Regra nº 0).
- **imagem-ia** — `custom-skills/imagem-ia/SKILL.md` — rotas de IA (MegaGen, Qwen/SiliconFlow, Z.ai, Horde) com o status real de cada chave. Usar: só por pedido do dono; travada sem chave (ver a tabela de status).
- **imagem-flux** — `custom-skills/imagem-flux/SKILL.md` — API BFL FLUX (FLUX.2 pro/max/klein, Kontext) a partir da foto real; chave só via env/cofre. Usar: só por pedido do dono, com chave válida.
- **ferramentas-ia** — `custom-skills/ferramentas-ia/SKILL.md` — mapa das ferramentas de IA gratuitas com status real. Usar: antes de escolher ferramenta.
- **restyle-3d-cg** — `custom-skills/restyle-3d-cg/SKILL.md` — foto de pessoa reestilizada como animação 3D CG infantil. Usar: só quando o dono mandar foto + prompt.

### 2 — Tipos de peça (o que a imagem vira)

- **carrossel-perfume-v5** — carrossel, 4 slides, padrão J'adore.
- **carrossel-sem-estoque** — carrossel de perfume sem estoque, sem preço em lugar nenhum.
- **carrossel-5-formatos** — 5 formatos de retenção de deslize, um por carrossel.
- **carrossel-edits-tecnicas** — 4 técnicas do tutorial Edits (Poppins, bloco amarelo #FFF3C6, estrelas).
- **carrossel-fura-bolha** — 7 passos para furar a bolha (gancho, recaptura, CTA).
- **carrossel-longo-10-slides** — narrativo, 10 slides, foto ↔ texto.
- **carrossel-prompts-ia** — 7 slides com 5 prompts prontos para a seguidora colar na IA.
- **series-tematicas** — séries por nota/família/duelo/um perfume só.
- **novos-criativos** — 8 formatos de diversificação (duelo, 1 perfume 3 ocasiões, guia de Natal, adivinha, guia de aplicação, bastidores, depoimento, enquete).
- **boa-noite-ritual** — carrossel 7 slides, ritual noturno com horários.
- **tweet** — Tipo 1 stories 720x1280 + Tipo 2 carrossel.
- **stories-validados** — reutilizar uma das 66 stories já validadas (`qc/stories/validados/`), sem repetir.
- **mitos-verdades / carrossel-conselhos / carrossel-verdade-mentira** — séries da Moça dos Perfumes.
- **cartao-pix** — cartão Pix impresso (QR original, 2 por A4).
- **carrossel-relojoaria** — peças da Relojoaria (Facebook).

### 3 — Vídeo a partir da imagem

- **reels-narrados** — reels 9:16 narrados, da foto real.
- **reels-transicoes** — reels cinematográficos (ffmpeg, xfade, GLSL).
- **reels-cortes-legendas** — cortes verticais a partir de vídeo longo (transcrição local faster-whisper, reframe 9:16, legendas padrão MiMi).
- **edicao-video** — montagem multi-clipes → reel e montagem de produto com espinha de vendas (gancho → dor → demo → prova → CTA); só o método do OpenChatCut, app não instalado.
- **stop-motion** — filme/animação a partir de UMA foto base.
- **gta-cinematico** — universo GTA "The Luxury Experience".
- **storyboard-video-ia-mimi** (nossa, MIT) — storyboard still-first; ref. externa local `seedance-storyboard-generator` (sem licença, só consulta).
- **cinema-dna-mimi** (nossa, MIT) — ficha de linguagem 9:16; ref. externa local `cinema-dna-21x9x3` (sem licença, só consulta).
- **character-sheet-mimi** (nossa, MIT) — folha identidade Pillow/foto real; ref. externa local `muse-character-sheet` (ComfyUI, sem licença, só consulta).

Ver também: `skill-master/SKILL.md` (master geral), `master-instagram/SKILL.md` (sub-master do ramo Instagram), `regras-de-ouro/SKILL.md` (índice de regras).

## Beleza recuperada de novembro/2026 (o dono, 13/12)

Das regras de ouro de novembro (pasta Muse.ai, acervo em `qc/arquivo-novembro-2026/`): vender a sensação, não o frasco; photo dump atmosférico (ingredientes/notas de banco gratuito + foto real, pouco texto, 4:5); Aesthetic Carousel (sequência visual intencional, paleta/luz conversando entre slides, nada supereditado). Índice em `regras-de-ouro/SKILL.md` §7. Regras 0–4 seguem por cima.

## Relacionadas

`imagem-python` · `imagem-ia` · `imagem-flux` · `foto-produto` · `qc` — este sub-master só mapeia o ramo

## Enriquecimento operacional (13/12/2026)

### Decisão de rota em 4 perguntas (antes de abrir qualquer sub-skill)
1. **Tem foto real aprovada?** Não → parar e avisar (Regra nº 0). Foto de banco (`busca-imagens-banco`) serve para fundo/prop/ingrediente atmosférico, nunca substitui o frasco.
2. **A cena existe na foto ou precisa nascer?** Existe/compor texto/fundo estendido/recorte → `imagem-python` (padrão). Precisa de cena nova integrada → IA só com ordem do dono (`imagem-ia` status de chave primeiro; prompt em `prompts-mimi` com bloco fixo + dialeto do modelo (§3.10; FLUX sem negativo); hero primeiro, conferir rótulo antes do resto — `foto-produto` passos 6–7).
3. **É foto de produto para loja/anúncio ou peça de feed?** Loja/anúncio → `foto-produto` (slots hero/ângulo/escala/detalhe/lifestyle, veredito manter/talvez/rejeitar). Feed/story → skill do tipo (§2 da árvore).
4. **Vai virar vídeo?** Nascer já 9:16 nativo quando possível — crop de cobertura de slide 4:5 corta pontas de frase (limitação registrada em `reels-transicoes`); fundo desfocado da própria foto é colagem e reprova.

### Sequência mínima de qualquer imagem
Foto-modelo → catálogo + POSTADOS + paleta → storyboard/beat → gerar/montar (1 variável por vez ao corrigir; peça errada descarta só ela) → texto composto no builder (`legendas-instagram`: corpo ≥40px a 720x1280, nunca nu sobre a foto, meio do quadro é do produto) → metadados MiMi → `qc_check.py` 0 falhas → aprovação/semana aprovada → POSTADOS.

### Erros a evitar
- Prometer IA sem chave/saldo (conferir tabela de `imagem-ia` §1/§5 antes de prometer prazo).
- Gerar lote inteiro antes de validar a hero: rótulo distorcido em lote = lote perdido (Horde distorce rótulo — Invictus BC 116 reprovado 3x; boa noite por IA reprovada 3x, ver `boa-noite`).
- Photo dump/Aesthetic Carousel (§7 novembro) virando slides aleatórios: paleta e luz conversam entre slides; atmosférica só de banco gratuito ou gerada da foto do produto, com metadados MiMi.
- Texto na imagem gerada; metadado de IA; apagar foto enviada pelo dono (aprovada sempre).

### Aceite
Rota declarada, foto-modelo nomeada, hero conferida a olho (rótulo legível, frasco inteiro), QC 0 falhas. Este sub-master só mapeia: detalhe mora na sub-skill dona.

## Qualidade semana 1 — lote de imagem (o dono, 15/12/2026)

Procedimento dono em `edicao-video` §6 (preset fechado + storyboard em
lote com a grade, QA inteiro, correção por trecho, registro em
`qc/qualidade/registro-pecas.csv`; linha de base em
`your_files/linha-de-base-criativos-mimi-2026-12-15.md`). Para imagem/
carrossel: preset leve por formato fechado com a grade (paleta 60-30-10,
fonte, @, CTA, foto real integrada — Regras 0–3), storyboard curto por
slot (capa → slides → CTA, objetivo A/B/C, gancho G#) aprovado em lote
antes de gerar, hero conferida antes do resto do formato, `qc_check.py`
0 falhas por peça e registro de tempo/QC de primeira/rodadas no CSV.
Peça errada descarta só ela; correção mexe numa variável por vez.

### Padrão visual adotado (24/12/2026)
Toda rota de imagem entrega no padrão oficial de `mimi-criativos` § Padrão ADOTADO (notas em cena, fusão ao ambiente, proporção, fundos/cores alternados, texto sempre visível, metadata MiMi); QC reprova fora dele. Exemplo aprovado: pack Sapatinho bc-124.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
