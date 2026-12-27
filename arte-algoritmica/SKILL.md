---
name: arte-algoritmica
display_name: Arte Algorítmica MiMi
description: Arte generativa (p5.js) para fundos e padrões de posts da MAISON de MiMi — texturas, campos de fluxo e padrões paramétricos dentro das paletas P01–P12. Use quando precisar de um fundo ou textura novo para carrossel, story ou capa. NUNCA gera o frasco (Regra 0) — só fundos e texturas, compostos depois com a foto real.
---

# Arte Algorítmica — MAISON de MiMi

> Fonte adaptada: `algorithmic-art` (Anthropic Skills, pacote externo 2026-12-09).
> Auditoria de segurança: LIBERADA — templates locais inertes, sem execução de
> código de terceiros. Leia antes: `mimi-criativos/BRAND-CONTEXT.md` (regras 0–12),
> `qc/REGRAS.md` (QC 0–4) e `sistema-cores-60-30-10/SKILL.md` (paletas P01–P12).

## O que é — e o que NÃO é

- **É:** um gerador de **fundos e texturas** por código (p5.js): campos de fluxo,
 partículas, Voronoi, padrões geométricos — sempre com seed reproduzível.
- **NÃO é:** gerador de frasco, de foto de produto nem de imagem final com texto.
 O frasco vem SEMPRE da foto real (`foto-produto`, `imagem-python`); o texto é
 composto depois, no builder (`legendas-instagram`). A arte generativa é só o
 **fundo** sobre o qual a foto real se integra — nunca uma colagem por cima
 (Regra nº 2 do QC: a foto tem que nascer junto com o fundo, com luz e sombra
 coerentes; fundo desfocado da própria foto continua proibido).

## Regras da marca (valem por cima da fonte)

1. **Regra 0 — foto real como base.** Sem foto modelo, parar e avisar. A arte
 generativa nunca substitui a foto do produto nem inventa frasco, rótulo ou cor.
2. **Paletas SÓ P01–P12** (`sistema-cores-60-30-10`). P01 é a padrão; nunca repetir
 a mesma paleta em dois posts seguidos do mesmo formato. Registrar a paleta
 usada em `POSTADOS.md`/`.json` junto com a peça.
3. **Base azul #1A2E5A (60%)** salvo quando a paleta escolhida disser outra coisa
 (P02 bege J'adore só no padrão J'adore explícito).
4. **Nunca escrever texto na imagem gerada.** Sem nome de marca designer, sem
 "comenta X que eu te mando", sem preço na arte (preço só quando em estoque,
 e fora da imagem — na legenda/builder).
5. **Metadados MiMi (Regra nº 3 do QC)** em toda imagem entregue: Make Xiaomi,
 Model 2207117BPG, Artist Maison de MiMi, Copyright © Maison de MiMi, Software
 Maison de MiMi, ImageDescription "Maison de MiMi — a maior referência em
 perfumes árabes e importados | fabiana.eu.org", DateTime da criação, sem GPS.
 Corrigir com `qc_check.py --fix`; imagem boa sem metadados nunca é descartada.
6. **Anti-repetição:** gancho, texto, cor e CTA nunca repetem entre posts —
 conferir `POSTADOS` antes de criar. Cada fundo novo precisa de padrão visual
 novo (não repetir o J'adore).
7. **Voz da Fabiana** quando houver texto associado à peça (a Moça dos Perfumes
 fala em primeira pessoa); tom luxuoso/misterioso para árabes noturnos, leve e
 feminino para cremes e fragrâncias diurnas.

## Fluxo em 2 passos (adaptado da fonte)

### Passo 1 — Filosofia algorítmica (.md, 4–6 parágrafos)

Nomear o movimento (1–2 palavras, ex.: "Turbulência Orgânica", "Seda em Fluxo")
e descrever como ele se expressa em código: processos computacionais, campos de
ruído (Perlin), partículas, variação paramétrica, emergência. A filosofia guia o
algoritmo — não é menu de padrões. **Adaptação MiMi:** a filosofia já nasce
amarrada a UMA paleta P01–P12 e a UM formato (carrossel, story
1080x1920, post) — a paleta não é escolha livre do algoritmo.

Exemplos da fonte, traduzidos para a MiMi:

| Movimento (fonte) | Leitura MiMi |
|---|---|
| Organic Turbulence — caos contido por lei natural, flow field de Perlin | Fundo de story noturno (P06 café / P09 preto+dourado): partículas lentas, trilhas douradas sobre o azul escuro |
| Quantum Harmonics — interferência de fases, mandalas emergentes | Padrão geométrico sutil de capa de carrossel (P01): interferência em creme sobre azul, nunca competindo com o frasco |
| Recursive Whispers — auto-similaridade, L-systems, proporção áurea | Textura de fundo de guia de presente (P03 verde pinheiro): ramificações em latão, discretas |
| Field Dynamics — forças invisíveis visíveis pelos rastros | Fundo de reel/capa (P08 azul+coral): fluxo suave numa direção só, sem balanço |
| Stochastic Crystallization — Voronoi / circle packing até o equilíbrio | Textura de fundo claro (P05 rosa blush / P07 sálvia): células suaves, tom sobre tom |

### Passo 2 — Implementação p5.js (artefato HTML único)

- **Seed sempre:** `randomSeed(seed); noiseSeed(seed);` — mesma seed, mesma saída.
- **Parâmetros:** quantidades, escalas, velocidades, probabilidades, ângulos —
 tudo que o sistema precisa ter de ajustável, com controles (sliders) no artefato.
- **Canvas nos formatos MiMi:** 1080x1350 (carrossel), 1080x1920 (story),
 1080x1080 (post). Nada de 1200x1200 genérico.
- **Cores fixas da paleta escolhida** (60/30/10) — sem seletor de cor livre no
 artefato: a paleta é decisão de marca, não do usuário do gerador.
- **Artefato único autocontido:** p5.js via CDN + algoritmo + controles inline.
 **Adaptação MiMi — sem a marca Anthropic:** o template original
 (`templates/viewer.html`) traz branding Anthropic (fontes Poppins/Lora, cores
 claras, gradiente). NÃO usar esse branding: o artefato MiMi usa fundo azul
 #1A2E5A, texto creme #FFF8EC, destaque dourado #CBAD51, e só a estrutura
 (Seed → Parâmetros → Ações: Regenerar / Resetar / Baixar PNG) é aproveitada.
- **Exportar o fundo como PNG** e compor a peça final em Python
 (`imagem-python` — rota preferencial de geração da MiMi), nunca colar a foto
 por cima do PNG como camada solta: a integração frasco+fundo passa pelo QC.

## Semente conceitual (da fonte)

Antes de implementar, identificar o fio conceitual sutil do pedido (ex.: a
família olfativa do perfume — âmbar, oud, floral — sugerida em densidade,
velocidade e cor do fluxo, sem anunciar). Quem conhece o perfume sente; quem
não conhece só vê uma composição bonita. Nunca literal, nunca escrito na arte.

## Limitações

- Só fundos/texturas. Não gera frasco, foto, rosto da Fabiana, texto nem peça
 final — tudo isso é de `foto-produto`, `imagem-python`, `imagem-ia` e do builder.
- p5.js via CDN exige navegador com internet para o artefato interativo; o PNG
 exportado é o entregável, não o HTML.
- Padrões muito densos ou de alto contraste reprovam no QC se competirem com o
 frasco — o fundo é coadjuvante: densidade baixa, contraste contido, respiro
 no centro onde vai o frasco.
- Não há validação automática de paleta: conferir P01–P12 e a rotação à mão
 antes de entregar (ver `sistema-cores-60-30-10`).

## O que ficou de fora da fonte original e por quê

- **Branding Anthropic do template** (Poppins/Lora, cores claras, gradiente):
 trocado pela identidade MiMi (azul #1A2E5A, creme, dourado).
- **Seletores de cor livres no artefato:** removidos — a cor é decisão de marca
 (paletas P01–P12 com rotação), não escolha do gerador.
- **"Galeria de 100 variações / seeds 1–100":** fora — cada peça MiMi é única e
 registrada em POSTADOS; variação em massa gera repetição.
- **Ênfase repetida em "craftsmanship / mestre"** da fonte: cortada — verborragia
 que não muda o resultado; o QC é quem atesta a qualidade.

## Skills relacionadas

- `sistema-cores-60-30-10` — paletas P01–P12 e rotação (fonte da verdade de cor)
- `imagem-python` — composição final da peça (rota preferencial)
- `foto-produto` — a foto real que vai sobre o fundo
- `qc` — Regras 0–4, aprovação final
- `legendas-instagram` — texto sobre imagem (nunca dentro da arte gerada)
- `postados` — conferir antes de criar (anti-repetição)

## Ver também / Combina com

- [sistema-cores-60-30-10](../sistema-cores-60-30-10/SKILL.md) — toda arte generativa nasce amarrada a uma paleta P01–P12 e à rotação 60-30-10; a paleta é decisão de marca, nunca do algoritmo.
- [mimi-criativos](../mimi-criativos/SKILL.md) — as regras 0–12 do BRAND-CONTEXT (foto real, anti-colagem, metadados, voz da Fabiana) valem por cima desta skill.
- [foto-produto](../foto-produto/SKILL.md) — o fundo generativo só existe para receber a foto real do produto; o frasco nunca é gerado aqui.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — a semente conceitual do fundo (densidade, velocidade e cor do fluxo) pode sugerir a família olfativa do perfume, cujas notas e família vêm do catálogo verificado.

## Enriquecimento operacional (13/12/2026)

**Procedimento (fundo novo sem quebrar a casa):**
1. Nomear a lacuna: qual formato/slot precisa de fundo e qual paleta P01–P12 entra (conferir rotação em `postados`); sem lacuna, não gerar variação por gerar.
2. Filosofia curta amarrada a paleta + formato + família olfativa do catálogo (densidade/velocidade/cor sugerem, nunca anunciam).
3. Implementar com seed fixa e parâmetros nomeados; canvas no formato MiMi exato; cores só da paleta, sem seletor livre.
4. Exportar PNG do fundo e compor a peça em Python com a foto real integrada (sombra/luz coerentes — Regra nº 2); texto só no builder.
5. QC visual no tamanho final: centro com respiro para o frasco, contraste contido, metadados MiMi e paleta registrada.

**Exemplo da casa:** "Turbulência Orgânica" em P06/P09 para story noturno de árabe (trilhas douradas lentas sobre fundo escuro) × "Cristalização Estocástica" em P05/P07 para fundo claro tom sobre tom — mesmo motor, paletas e climas opostos, nenhum dos dois repetindo o bege do J'adore.

**Erros registrados a evitar:** fundo denso/contrastado competindo com o frasco; foto colada sobre o PNG como camada solta; galeria de 100 seeds virando repetição disfarçada; branding/cor livre do template original; texto ou preço dentro da arte; fundo generativo usado para "criar" o perfume que falta foto.

**Critério de aceite/QC:** seed reproduzível registrada, paleta e rotação conferidas, frasco real integrado sem colagem, `qc_check.py` 0 falhas. Fundo bonito que rouba o frasco reprova.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
