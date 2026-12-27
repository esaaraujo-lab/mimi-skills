---
name: diagramas-isometricos
display_name: Diagramas MiMi
description: Figuras isométricas SVG interativas que explicam um conceito de perfumaria como um objeto físico real — ex.: como funciona a fixação, o que é sillage/projeção, a pirâmide olfativa como mecanismo, como o frasco spray funciona, a jornada do pedido na loja. Use quando o conteúdo educativo da MiMi pedir um diagrama que se entende vendo a máquina funcionar, e não um carrossel de texto. Figuras explicam CONCEITOS, nunca o produto: o frasco de um perfume nunca é gerado aqui (Regra nº 0 — só a foto real).
---

# Diagramas Isométricos — MAISON de MiMi

> Fundação — ler primeiro, nesta ordem: `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` (regras 0–12), `~/workspace/qc/REGRAS.md` (QC 0–4), `~/workspace/custom-skills/catalogo-perfumes/SKILL.md` (e consultar `CATALOGO.json` sempre que citar um perfume da loja) e `~/workspace/custom-skills/curiosidades-perfumes/SKILL.md` (os fatos C1–C8 com fonte e confiança são a matéria-prima das figuras). As regras de lá valem por cima desta skill.
>
> **Fonte adaptada:** skill `anatomy` (wheresryan22/anatomy, MIT, zero dependências), auditada e liberada como **SEGURA COM RESSALVAS** em 09/12/2026. Fonte em `~/workspace/pacote-skills-mimi/externas/2026-12-09/anatomy/` — `SKILL.md` + `references/` (craft, kit, motion, verify, webgl, print, publish, react) + `kit/` + `examples/` + `scripts/`. **Nada da fonte é copiado para cá nem executado fora do fluxo de construir uma figura.** As ressalvas da auditoria estão na seção "Ressalvas da auditoria" abaixo e valem sempre.

## Identidade oficial

- **Loja:** MAISON de MiMi — perfumes árabes e importados
- **Instagram:** @maison.demimi
- **Site / Catálogo:** fabiana.eu.org
- **WhatsApp Business:** (11) 95854-6078
- **Idioma:** sempre em português

## Quem fala: a Moça dos Perfumes é a Fabiana

- As figuras explicam; quem explica é a Fabiana, em primeira pessoa, falando direto com quem lê ("eu", "você"). Título, dica e legenda da figura usam a voz dela.
- A figura em si não tem rosto nem foto: é um instrumento desenhado. A voz da Fabiana vive no título, na dica de interação e na legenda — nunca em texto flutuando dentro do desenho (ver "Texto").

## 1. O que é

Uma figura isométrica SVG interativa, densa, com muitas peças precisas, que explica uma ideia técnica como um objeto físico real — um mecanismo, um instrumento. O leitor entende o conceito porque reconhece a máquina. Cada número que a figura mostra vem do mesmo modelo que move as suas peças.

**A ideia central, herdada da fonte: o objeto é a explicação.** Não desenhar caixas, setas e rótulos. Inventar uma coisa real e bem-feita cujo funcionamento *é* o conceito.

### Mapeamento conceito → objeto (MiMi)

| Conceito (fato em `curiosidades-perfumes`) | Objeto |
|---|---|
| Fixação: concentração manda na duração (C3.1) | Um reservatório graduado com 4 câmaras (EDC/EDT/EDP/Extrait): a torneira de cada uma goteja na velocidade da sua concentração |
| Fixação: notas de fundo pesadas duram mais (C3.2) | Uma balança de pratos: de um lado as moléculas leves (cítricos) que evaporam, do outro as pesadas (âmbar, almíscar, oud) que ficam |
| Pirâmide olfativa: saída / coração / fundo | Uma torre de 3 andares com um elevador: o topo esvazia em minutos, o térreo fica horas |
| Projeção, sillage e fixação são 3 coisas (C4.1) | Um farol com 3 mostradores: bolha ao redor (projeção), rastro atrás (sillage), relógio (fixação) |
| Projeção cai com o tempo (C4.2) | Um mostrador de agulha que começa no máximo e desce ao longo do dia |
| Esfregar os pulsos apaga o perfume (C5.1) | Dois rolos: um deixa a tira intacta, o outro a amassa — o mostrador perde a abertura |
| Como o frasco spray funciona | Uma bomba de pistão em corte: gatilho, mola, válvula, tubo mergulhador e névoa |
| Jornada do pedido na loja | Uma esteira com estações: pedido → separação → embalagem → envio → entrega |
| Pele oleosa segura mais, pele seca evapora (C2.2/C2.3) | Duas esponjas sob o mesmo gotejador: uma retém, a outra deixa escorrer |
| Layering: dois perfumes combinados (C5.6/C5.7) | Duas torneiras que se misturam num só copo, com válvula de proporção |

Dois jeitos de falhar, já vistos na prática (fonte): **abstrato demais** (placas empilhadas, caixas com rótulo — não lêem como nada) e **plano e sem graça** (uma laje com poucas linhas — sem volume, sem peças, sem nada para descobrir). O remédio é o mesmo nos dois casos: uma máquina reconhecível, feita de muitas peças pequenas, precisas e com propósito.

## 2. Quando usar — e quando NÃO usar

**Usar** para conteúdo educativo da MiMi que pede entendimento de um mecanismo: fixação, projeção, sillage, pirâmide, concentração, aplicação, jornada do pedido, layering. Formatos de saída: página HTML interativa (site/blog da loja) e capturas estáticas (carrossel 4:5 ou stories 9:16) da figura.

**NÃO usar para:**
- **Gerar imagem de perfume — NUNCA (Regra nº 0).** A figura explica o CONCEITO, não o produto. O frasco de um perfume específico nunca é desenhado como imagem realista aqui; quando um perfume ancora a peça, a foto real dele entra no post/carrossel ao lado da figura, nunca dentro do SVG como imagem gerada. No mecanismo do spray, o frasco é um sólido esquemático genérico (um cilindro com bomba), não um produto da loja.
- Repetir o que `curiosidades-perfumes` já cobre em texto: esta skill é a **linguagem visual** dos fatos de lá, não um segundo banco de afirmações. O fato vem de lá (com código C, fonte e confiança); aqui só se desenha.
- Substituir carrossel, stories ou reel quando o assunto não tem mecanismo: sem máquina, não há figura — usar `mimi-criativos` / `formatos-pesquisados`.

## 3. Regras da MiMi que se aplicam (resumo — texto integral na fundação)

- **Regras nº 0–4 do QC:** imagem modelo (só foto real do produto); padrão J'adore; nunca colagem; metadados da MiMi; movimento em vídeo dinâmico, sem balanço nem tremor. A figura é desenho vetorial, não foto de produto — as regras 0–2 não se aplicam ao traço do diagrama, mas proíbem qualquer frasco realista gerado dentro dele.
- **Nunca inventar nota, ml, preço, fixação ou estoque.** Todo dado de perfume vem de `CATALOGO.json`. O que não estiver no catálogo é "não informado". Fixação citada: no máximo o campo `fixacao` do catálogo, nunca além. Nunca prometer fixação absoluta.
- **Perfume sem estoque: sem preço em lugar nenhum** (nem na figura, nem na legenda, nem no readout). No lugar do preço, o CTA é "chama no DM ou no WhatsApp (11) 95854-6078".
- **Nunca usar nome de marca designer** em post de Brand Collection (regra 6); marcas árabes podem ser nomeadas. Nunca pedir "comenta X que eu te mando o link".
- **Paletas MiMi, sistema 60-30-10** (ver seção 5): base azul forte `#1A2E5A` (P01 é a padrão), rotação P01–P12, nunca a mesma paleta em dois posts seguidos do mesmo formato. Registrar a paleta usada junto com a peça em `POSTADOS.md`/`.json`.
- **REGRA ANTI-REPETIÇÃO:** conferir `POSTADOS.json` antes de criar; formato já postado não é novo — textos, ganchos, cores e CTAs novos; cada peça precisa de padrão visual próprio, nunca repetir o J'adore.
- **Toda postagem leva os 4 links** da loja, nesta ordem: Instagram, fabiana.eu.org, Marketplace, Facebook da loja (BRAND-CONTEXT §12).
- **Nenhuma peça vai ao ar sem aprovação do dono.** Rascunho primeiro, QC depois, postagem só com o ok dele.

## 4. Fluxo de trabalho

Trabalhar nesta ordem. Escrever o conceito e a lista de peças antes de qualquer geometria — a maior parte da qualidade é decidida aí.

1. **Dimensionar antes de começar.** Nomear o tamanho antes de qualquer outro trabalho.
 - **Figure:** um mecanismo, 40–80 peças, SVG com no máximo uma camada WebGL. Nomear o tamanho e construir sem perguntar. Não citar tempo ao dono — uma Figure costuma terminar em bem menos de uma hora.
 - **Hero:** um objeto denso, várias camadas WebGL ou um sujeito 3D, 80–150 peças. Cerca de 2–4 horas. Dizer o prazo, depois construir, salvo se ele pediu algo rápido.
 - **Epic:** um veículo, prédio ou planta inteira, com muitos sistemas em movimento, ou o modo 3D em mais de um sujeito. 6 horas ou mais. **Não começar.** Dar a estimativa, propor uma versão Hero que mantém o núcleo da ideia e listar o que a versão completa acrescentaria. Construir o Epic só quando o dono escolher.
 - Qualquer que seja o tamanho, ter uma página que abre no navegador dentro da primeira hora e aprofundar a partir daí.
2. **Verdade primeiro.** Levantar os números e o comportamento reais do que está sendo explicado: tamanhos, contagens, limiares, curvas. O readout, o movimento e a legenda têm que ser verdadeiros. Quando der, escrever o modelo como um pequeno módulo puro (como o `rig.ts` do test-rig) e comandar tudo a partir dele. **Fonte dos números de perfume: `CATALOGO.json`. Fonte dos fatos: `curiosidades-perfumes` (código C + confiança). Sem fonte confiável, marcar "não verificado — confirmar com o dono" e não publicar.**
3. **Inventar o objeto.** Escolher uma máquina, ferramenta, instrumento ou móvel cujo mecanismo mapeie um-para-um o conceito. Dizer numa frase o que se move e o que esse movimento significa. Nunca copiar uma imagem de referência: pegar o acabamento dela, não o objeto.
4. **Lista de peças.** Escrever no mínimo 40 peças (40–80 numa Figure, 80–150 numa Hero), agrupadas: base (placa, pés, ranhura, parafusos de canto, placa de rótulo, régua), estrutura (postes, trilhos, barras, batentes), mecanismo (carro, buchas, molas, êmbolo, agulha), controles (botão serrilhado, parafuso de polegar, coroa) e o sujeito em si — a única peça iluminada. Cada peça assenta sobre outra peça. `references/craft.md` da fonte tem o vocabulário de peças com receitas.
5. **Planejar o mundo.** Unidades de mundo de cerca de 1 px da coisa real: x e y no chão, z para cima. Azimute 45° por padrão (35–60° para mostrar o lado longo), elevação 30° (mais alta, como os 44° do ripple tank, para olhar dentro de algo aberto). Ajustar com `fitProjection`.
6. **Construir a geometria uma vez.** Pré-computar cada caminho estático num módulo de geometria com o kit (`slabOf`, `cylinder`, `extrude`, `planOutline`, `topTicks`, `knurl`, `coil`, `radialTicks`); peças redondas em qualquer eixo vêm de `kit/lathe.mjs`, tubos e cabos de `kit/tube.mjs`. Peças móveis são construídas uma vez na posição de repouso e movidas com `translateAlong`. Só peças cuja forma muda são reconstruídas por quadro.
7. **Pintar de trás para frente, de baixo para cima.** Ordenar com `depthOf`; dividir o que envolve outra peça em metade traseira e metade dianteira. Com tubos, cabos ou peças redondas: registrar cada item com `A.recorder`, deixar `A.settle` medir a profundidade verdadeira onde dois itens se sobrepõem e terminar com `A.auditOrExit`. Rotear tubos antes de desenhá-los: portas reais nas duas pontas, pernas ao longo da estrutura, cruzamentos em retas, colares abrindo folga no tubo.
8. **Enquadrar.** Colocar a figura num cartão: `Fig n` no canto superior esquerdo, título curto no superior direito, dica de interação no inferior esquerdo e o readout ao vivo no inferior direito. Chaves de legenda e uma legenda verdadeira vão sob o cartão. Palavras ficam fora do desenho, salvo no máximo um rótulo minúsculo gravado.
9. **Dar vida.** Movimento calmo baseado em tempo: seguimento exponencial ou molas reais. Um tour parado entra em loop quando ninguém toca. A figura responde a ponteiro e teclado, para quando sai da tela e fica parada com movimento reduzido. Ver `references/motion.md` da fonte. **Regra nº 4 do QC vale aqui também: movimento deliberado, contínuo, numa direção só, sem balanço, sem tremor, sem vai-e-vem.**
10. **Verificar como um crítico.** Antes de terminar: zoom a 4× (sobre o sujeito e o mecanismo numa Figure; sobre o desenho inteiro numa Hero ou Epic) e acrescentar as peças reais que faltam onde houver região lisa. Capturar desktop, telefone (390 px de largura), hover e vários momentos do movimento com `scripts/capture.mjs`; usar `scripts/drive.mjs` para sequências e a pose desmontada. **Auditoria geométrica a zero:** `node build.mjs --audit` tem que terminar em `audit passed`, com cada linha de falha em 0. **Checagem de linhas a zero:** `node scripts/lines.mjs page.html` tem que imprimir `line ends: 0` — cada costura, régua, nervura, tique e ponteiro termina num traço, num ponto ou num contorno. Ler cada PNG gerado. Checklist completa: `references/verify.md` da fonte.

## 5. Visual MiMi (adaptação das regras de craft da fonte)

A fonte trabalha em "cor de papel" com 4 tons por face. Na MiMi, a cor de papel é a paleta 60-30-10 da peça:

- **Hierarquia de tons.** Base e pés em `lo`, estrutura em `mid`, sujeito em `hi`. Exatamente **um** destaque é `lit` (a peça que o leitor deve observar). Ranhuras em `faint`, tiques menores em `lo`, maiores em `mid`, marca zero em `hi`. Cor só quando a cor é o assunto (ex.: as 3 medidas de C4.1 em 3 cores).
- **Paleta.** A dominante (60%) é a da paleta escolhida (P01 azul forte `#1A2E5A` por padrão); a secundária (30%) pinta blocos e faixas; o destaque (10%) é o dourado `#CBAD51` (ou o destaque da paleta P02–P12) e só aparece em rótulo, filete e CTA. Nunca repetir a paleta do post anterior do mesmo formato. Texto claro sobre escuro, escuro sobre claro — conferir contraste antes do QC (ver `legendas-instagram`).
- **Sólidos, não wireframes.** Cada peça é preenchida e pintada em ordem, de modo que o que está na frente esconde o que está atrás. Sem arestas transparentes, sem linhas tracejadas escondidas.
- **Detalhe pequeno e preciso, nunca ruído.** Chanfros de 0,4–1,6; ranhuras recuadas 3–5 da borda; parafusos como pontos de 0,4–0,55 com anel nos cantos das placas; serrilhado nos botões; tiques de régua a cada 4–5 unidades, maior a cada 5º; placa de rótulo com 3 linhas de régua. Cada detalhe pertence a uma peça.
- **Linhas resolvem.** Cada linha termina em algo: uma face, outra linha ou um ponto terminal. Sem linhas-guia, balões, setas de dimensão ou rótulos flutuando no ar. Nenhum tubo ou cabo atravessa nada — nem outro tubo, nem sólido — em repouso, desmontado ou em qualquer quadro da explosão. Peças se encontram face a face, tangentes ou borda-sobre-superfície, nunca afundadas.
- **Superfícies curvas com sombreamento suave, nunca em escada.** Nós curvos marcados como suaves; corpos longos cortados com `G.bandsOf`; esferas com `G.sphereOf`.
- **Uma textura termina numa borda real ou some em fade.** Nervuras, círculos de parafusos, réguas e costuras nunca param no meio de uma superfície.
- **Volume.** Dar espessura real às coisas, fazê-las apoiar-se umas nas outras, com um halo suave sob a base e sob tudo o que estiver suspenso.
- **Composição.** Centralizar a figura, ocupando cerca de 55–65% do cartão. Manter escala consistente num conjunto de figuras. Tem que continuar legível a 390 px de largura (telefone).
- **Texto.** Na figura interativa, o texto vive no cartão (título, dica, readout) e na legenda sob ele — nunca dentro do desenho, salvo um rótulo gravado minúsculo. Nas capturas estáticas para Instagram, o texto faz parte da figura educativa por desenho (não é foto de produto): manter curto — uma ideia por slide, frase principal de no máximo 8 palavras — e legível (ver `legendas-instagram`: corpo mínimo, bold, nunca texto nu sobre a arte — bloco, contorno ou faixa).

## 6. Kit e requisitos técnicos (fonte)

O kit está na fonte, em `~/workspace/pacote-skills-mimi/externas/2026-12-09/anatomy/kit/` — não copiar, usar no lugar:

| Arquivo | Uso |
|---|---|
| `kit/iso-kit.ts` / `kit/iso-kit.mjs` | O núcleo inteiro: câmera, sólidos, biblioteca de peças, renderizador SVG, construtores de cartão e página, CSS (`ISO_CSS`) |
| `kit/iso.css` | `ISO_CSS` escrito; importar uma vez, `class="iso"` no wrapper (`data-theme="light"` para o tema claro) |
| `kit/react/draw.tsx` / `kit/react/live.tsx` | Componentes React e hooks de vida (só se o destino for React/Next.js — o padrão MiMi é HTML standalone) |
| `kit/lathe.mjs` | Peças redondas em qualquer eixo, `rodOut`, `fillet` |
| `kit/tube.mjs` | Tubos e cabos em pedaços ordenáveis por profundidade, com anéis e folgas |
| `kit/audit.mjs` | Prova a geometria (`recorder`, `settle`, `auditOrExit`) |
| `kit/gl.mjs` | Camada WebGL para shaders dentro do desenho |
| `scripts/capture.mjs`, `scripts/drive.mjs`, `scripts/lines.mjs` | Capturas, sequências e checagem de linhas em Chrome headless |
| `scripts/print.mjs`, `scripts/print-sheet.mjs` | Folhas A4/Letter imprimíveis (pôster, desenho, detalhada) — opcional, ver seção 8 |
| `scripts/inline-kit.mjs` | `kitScript`, `glScript`, `turnScript` para embutir o kit numa página standalone |

**Requisitos:** Node.js 20.10+ e Chrome ou Chromium para as verificações (capturas e auditoria geométrica). Sem eles, não há como verificar — e figura sem verificação não vai ao ar.

**Dois caminhos de construção:**
- **HTML standalone, SVG estático, blog ou site não-React (padrão MiMi):** escrever um build como `examples/dial-indicator/build.mjs` — importa `kit/iso-kit.mjs`, monta strings com `solidSvg`, `lineSvg`, `dotsSvg`, `wireSvg`, `faceTextSvg`, envolve com `figureSvg` e `plateHtml` e grava a página com `pageHtml`. Para um `.svg` sozinho, usar `figureSvg({ standalone: "dark" | "light" })`.
- **React/Next.js:** copiar `kit/` para o projeto e seguir `references/react.md` da fonte. Só quando o destino exigir.

**Exemplos da fonte — abrir o mais próximo antes de começar:**
- `examples/dial-indicator/` — o menor: um relógio comparador num suporte (~300 linhas). Começar por ele.
- `examples/test-rig/` — a barra de qualidade do desenho em si (53 sólidos, ~470 paths): botão de vidro sobre carro com mola, sonda e relógio lendo a inclinação.
- `examples/spot-plate/` — referência para formas que se fundem e um controle comandando muitas peças.
- `examples/raptor-engine/` — a barra para shaders WebGL e tubulação densa; desmonta em 11 conjuntos.
- `examples/arcade-cabinet/` — referência para corte (cutaway) com mecanismo visível e `node build.mjs --audit`.
- `examples/ripple-tank/`, `examples/desk-computer/`, `examples/turning-dial/` — tanque de ondulação (44° de elevação), computador de mesa e modo 3D (beta, ver seção 8).

## 7. WebGL dentro do desenho (só quando vale)

Usar shader só para o que linhas não desenham: fogo e exaustão, água e cáusticas, luz de lâmpada real, brilho, vapor. As peças continuam SVG. Regras nucleares (fonte, `references/webgl.md` — ler antes de escrever qualquer shader):

- **Três camadas:** SVG traseiro (o que o efeito cobre), canvas com o efeito (`pointer-events: none`), SVG dianteiro (o que cobre o efeito).
- **Espaço do mundo, mesma câmera.** Todo ponto do shader nasce de `onFloor`, `onWallX`, `onWallY` ou do raio `rayOf(vb) + t·towardViewer`.
- **Nada estoura (pop).** Cada uniforme segue um envelope com ataque e decaimento (`burst` para eventos, `settle` para níveis). Mudança de fase é crossfade guiado pela grandeza física.
- **Sem cortes duros.** Cada termo chega a zero antes de qualquer `if`, limite ou borda do canvas.
- **Tema claro é desenhado para papel:** alfa pré-multiplicado normal, nunca screen; escrever a cor que o papel deve mostrar. Um brilho é um corpo saturado com núcleo pálido, borda colorida e piso de alfa.
- **Contenção.** Limitar o device ratio a 1,5 e renderizar só enquanto o efeito estiver ativo e na tela. Movimento reduzido recebe um quadro parado, e o SVG tem que continuar legível sem WebGL.
- **Na MiMi, shader é exceção, não padrão:** a maioria das figuras é SVG puro. Shader só quando o dono pedir o efeito (ex.: vapor/nuvem do spray, luz sobre o frasco esquemático) — e nunca para simular foto de produto.

## 8. O que ficou de fora da fonte original (e por quê)

- **Modo 3D (`turn.mjs`, `references/3d.md`) — fora da v1.** Está em beta na fonte (provado num exemplo e numa figura de teste, não numa figura de produção) e custa 15–20 minutos de verificação por figura. Só entra se o dono pedir um sujeito que gira de verdade; até lá, o movimento é o do §4 passo 9 (tour, molas, desmontagem).
- **Publicação na galeria da comunidade (`scripts/publish.mjs`, `references/publish.md`) — bloqueada por padrão.** Ver "Ressalvas da auditoria".
- **Impressão A4 (`scripts/print.mjs`, `references/print.md`) — opcional, não padrão.** Pôster/desenho/detalhada só quando o dono pedir material impresso para a loja (ex.: folheto explicativo no balcão). Não faz parte do fluxo de Instagram.
- **Exemplos de engenharia da fonte** (raptor-engine, arcade-cabinet, desk-computer) — ficam como referência de técnica, não de assunto: nenhum conceito de foguete, fliperama ou computador vira peça da MiMi.
- **React/Next.js como caminho principal — fora.** O destino MiMi é HTML standalone / captura estática; React só se o site da loja exigir.

## 9. Ressalvas da auditoria (09/12/2026 — SEGURA COM RESSALVAS)

1. **`scripts/publish.mjs` publica a figura na galeria pública da comunidade Anatomy — SÓ quando o usuário pedir explicitamente.** Nunca publicar sem ordem expressa do dono. Nada é enviado para a galeria por conta própria, em nenhum fluxo, nem como "bônus" ao fim de uma figura.
2. **`scripts/session.mjs` lê o log local da sessão para estatísticas — só local, nada enviado.** Não há exfiltração; mesmo assim, não rodar fora do fluxo de construção da figura.
3. **Requisitos de ambiente:** precisa de Node.js 20.10+ e Chrome/Chromium para as verificações (capturas e auditoria geométrica). Sem eles, a figura não pode ser verificada — e figura sem verificação não vai ao ar.

## 10. Entrega e QC

- **Entregáveis por figura:** (a) página HTML standalone interativa; (b) capturas PNG desktop + telefone 390 px (+ hover e momentos do movimento, quando houver); (c) legenda em pt-BR na voz da Fabiana + os 4 links da loja; (d) registro em `POSTADOS.md`/`.json` (tema, paleta usada, perfume-âncora se houver, formato).
- **Antes de mostrar ao dono:** auditoria a zero, linhas a zero, zoom 4× lido em PNG, legível a 390 px, dados conferidos no `CATALOGO.json`, paleta registrada, anti-repetição conferida em `POSTADOS.json`.
- **Depois da aprovação:** a figura interativa pode ir para o site/blog; as capturas viram carrossel/stories seguindo `mimi-criativos` e `legendas-instagram`. Nada é publicado pela skill — o dono aprova e posta.

## Referências da fonte (ler conforme a necessidade)

- `references/craft.md` — o visual em profundidade, vocabulário de peças, tabelas de tons, ordem do pintor, peças redondas, tubos, vistas explodidas, anti-padrões. **Ler antes de desenhar.**
- `references/kit.md` — a API, com assinaturas e exemplos.
- `references/motion.md` — comportamento ao vivo (loops, molas, tours, ponteiro, teclado, acessibilidade, movimento reduzido).
- `references/verify.md` — comandos de captura e drive, checklist de revisão (incluindo shaders) e falhas comuns.
- `references/webgl.md` — shaders dentro do desenho. **Ler antes de escrever qualquer shader.**
- `references/walkthrough.md` — como o test-rig foi desenhado, passo a passo.
- `references/print.md` — folhas A4/Letter (só se o dono pedir impresso).
- `references/publish.md` — galeria da comunidade (**só com ordem expressa do dono**).
- `references/react.md` — divisão servidor/cliente em React (só se o destino exigir).
- `references/3d.md` — modo 3D beta (fora da v1 — ver seção 8).

## Ver também / Combina com

- [curiosidades-perfumes](../curiosidades-perfumes/SKILL.md) — os fatos C1–C8 com fonte e confiança são a matéria-prima das figuras; a figura é a linguagem visual deles, não um segundo banco de afirmações.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — todo dado de perfume citado na figura (notas, ml, preço, fixação) vem do CATALOGO.json; ausente = "não informado".
- [sistema-cores-60-30-10](../sistema-cores-60-30-10/SKILL.md) — a cor de papel da figura é a paleta 60-30-10 da peça (P01 padrão, rotação P01–P12), registrada junto com a peça.
- [mimi-criativos](../mimi-criativos/SKILL.md) — o BRAND-CONTEXT (regras 0–12) vale por cima desta skill: voz da Fabiana, anti-repetição, 4 links e aprovação do dono.
- [foto-produto](../foto-produto/SKILL.md) — quando um perfume ancora a figura, a foto real dele entra no post ao lado da figura, nunca um frasco desenhado dentro do SVG.
- [mitos-verdades](../mitos-verdades/SKILL.md) — as séries 5 verdades/5 mentiras usam os mesmos fatos C de curiosidades-perfumes; uma figura pode ilustrar um item aprovado da série.
- [copywriting](../copywriting/SKILL.md) — título, dica de interação e legenda da figura são escritos na voz da Fabiana; o copywriting rege essa escrita.

## Enriquecimento operacional (13/12/2026)

**Procedimento (conceito virando máquina):**
1. Escolher o fato em `curiosidades-perfumes` (código C, fonte, confiança) e dimensionar: Figure por padrão; Hero com prazo dito; Epic só com escolha do dono, propondo a versão Hero antes.
2. Verdade primeiro: números do modelo vêm do fato e, se citar perfume, do `CATALOGO.json`; sem fonte confiável, marcar não verificado e não publicar.
3. Inventar o objeto cujo mecanismo é o conceito e escrever a lista de peças (40–80 numa Figure) antes de qualquer geometria.
4. Construir com o kit da fonte no lugar (nada copiado para cá), pintar de trás para frente, texto no cartão/legenda — nunca flutuando no desenho.
5. Verificar como crítico: zoom 4x, capturas desktop + 390px, auditoria geométrica a zero e linhas a zero; só então mostrar ao dono.

**Exemplo da casa:** fixação por concentração (C3.1) como reservatório graduado de 4 câmaras (EDC/EDT/EDP/Extrait) gotejando na velocidade de cada concentração; pirâmide olfativa como torre de 3 andares com elevador. Se um perfume ancora a peça (ex.: J'adore, fixação até 8h no catálogo), a foto real entra ao lado da figura, nunca um frasco desenhado dentro do SVG.

**Erros registrados a evitar:** caixas/setas/rótulos abstratos ou laje plana sem peças; frasco realista gerado (Regra nº 0); readout com número que o modelo não produz; publicar na galeria da comunidade sem ordem expressa; movimento com balanço/tremor (Regra nº 4); figura sem verificação por falta de Node/Chrome indo ao ar mesmo assim.

**Critério de aceite/QC:** auditoria e linhas a zero, legível a 390px, dados conferidos, paleta registrada e legenda na voz da Fabiana com os 4 links. Sem verificação, não é entregável — é rascunho interno.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
