---
name: motion-design
display_name: Motion Design MiMi
description: Princípios de motion design aplicados às peças da MAISON de MiMi — timing, easing, coreografia, personalidade de movimento e os 12 princípios Disney adaptados, para reels, stories, carrosséis e a landing da loja. Define a identidade de movimento Premium da marca. Use quando planejar ou revisar qualquer animação da MiMi, antes de executar em video-remotion, animacao-gsap, stop-motion ou blender-3d. Não usa o Creator MCP remoto nem gera arquivo renderizado — só princípios e decisão.
---

# Motion Design — MAISON de MiMi

> **Leia primeiro:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` (regras 0–12) e `~/workspace/qc/REGRAS.md` (QC 0–4). Em conflito, valem as regras da marca.
> **Fonte:** princípios de motion da casa. **NÃO conectar o Creator MCP remoto** (ele mandaria briefs para servidor de terceiro) — usar só os princípios desta skill. Nada aqui gera arquivo renderizado; a execução é de `video-remotion`, `animacao-gsap`, `stop-motion` ou `blender-3d`.

## 1. Identidade de movimento da MiMi (decisão de marca)

Arquétipo único: **Premium** — elegante, mínimo, luxuoso, sofisticado.

| Constante | Valor MiMi |
|---|---|
| Curva assinatura (80% das animações) | `cubic-bezier(0.4, 0, 0.2, 1)` — em GSAP, `"power2.out"`; em Remotion, `Easing.bezier(0.16, 1, 0.3, 1)` |
| Paleta de durações | rápida 200 ms · padrão 350 ms · lenta 600 ms (UI/web); em vídeo, a cena dita o tempo (2–4 s a 0.75x) |
| Padrão de entrada | 20 px abaixo do alvo + fade, desacelerando; conteúdo entra 100 ms depois do cartão |
| Overshoot | 0% — nada de bouncy na MiMi (bouncy é Playful, não Premium) |

Tom por peça: luxuoso e misterioso (árabes noturnos) → movimento lento, controlado, arcos longos; leve e acessível (diurnos/cremes) → movimento um pouco mais rápido, ainda suave. A voz continua sendo a da Fabiana, a Moça dos Perfumes.

## 2. Ordem de decisão (antes de animar qualquer coisa — reformulada 15/12/2026, reels DggMDF1KAsF e Dgkv_jEJSEu)

Storyboard primeiro, movimento depois: animar sem cena aprovada é gastar render para descobrir o erro no fim.

1. **Storyboard aprovável:** tema → cenas numeradas (tipicamente 4–6), narração literal de cada cena e ponto de corte marcados, apresentados ao dono antes de gerar/renderizar qualquer quadro (formato do plano em `edicao-video` §5; identidade travada em `storymodel` quando houver Fabiana). Sem aprovação, não anima.
2. **Fonte de sincronia:** o movimento segue a palavra (timestamp por palavra, rota `reels-cortes-legendas`) ou a batida (detecção de beat local) — escolher uma por peça e registrar; gráfico de apoio entra/sai com a fala, nunca no ritmo genérico do template.
3. **Alvo emocional?** — elegância, calma, desejo (nunca urgência barata).
4. **Personalidade?** — Premium (sempre, salvo pedido expresso do dono).
5. **Propriedade primária?** — posição, escala, rotação ou opacidade (ver §5).
6. **Duração?** — tabela do §4 (UI) ou cena de 2–4 s a 0.75x (vídeo, §9).
7. **Família de easing?** — entrada desacelera, saída acelera, em tela suaviza os dois lados.
8. **Elemento herói?** — o frasco é sempre o herói; todo o resto é coadjuvante.
9. **Camadas secundária + ambiente?** — sombra, luz, pétala: sem elas a animação fica plana. Apoio gráfico (ícone, diagrama, textura, forma) se desenha em código (Python/Remotion/GSAP) antes de gastar crédito de imagem IA — mas gráfico desenhado **nunca** substitui nem imita o frasco: perfume é foto real integrada (Regras 0 e 2), e nada de texto sobre a foto.
10. **Regras de 1/3 e caminho contínuo?** — ver §6; em vídeo, as cenas ligam por um caminho só (§9, one-take), não por cortes que reiniciam o movimento.

## 3. Os três pilares (obrigatórios)

Toda animação tem que satisfazer os três antes de qualquer decisão técnica:

| Pilar | Pergunta | Decide |
|---|---|---|
| **Intenção emocional** | O que quem vê deve SENTIR? | easing, timing, amplitude |
| **Narrativa visual** | Qual a micro-história? | setup → ação → resolução |
| **Ofício** | Como fica crível? | física, movimento secundário, trajetória |

**Três camadas de movimento** (animação plana = camada faltando):
- **Primária:** a ação principal que o olhar segue (ex.: o frasco entrando, o zoom lento).
- **Secundária:** riqueza de apoio (sombra que chega 50 ms depois, luz atravessando o vidro).
- **Ambiente:** vida de fundo (gradiente respirando, pétala flutuando — sutil, nunca roubando o foco do frasco, Regra 0).

## 4. Duração e easing

### Duração (UI/web — landing da loja)

| Elemento | Duração |
|---|---|
| Micro-feedback / tooltip | 80–120 ms |
| Pressão de botão / toggle | 120–180 ms |
| Transição de ícone | 150–250 ms |
| Entrada/saída de card | 200–350 ms |
| Modal | 300–400 ms |
| Transição de página | 400–600 ms |
| Revelação dramática | 600–1200 ms |

Distância escala a duração: 100 px = base; 200 px = 1,3x; 400 px = 1,6x. **Entrada 30–50% mais longa que saída.** Feedback interativo: hover < 100 ms, pressão < 150 ms, assentamento 200–300 ms.

### Easing (direção manda)

- **Entrada** → desacelerar (começa rápido, pousa suave): família ease-out.
- **Saída** → acelerar (começa suave, sai rápido): família ease-in.
- **Em tela** → suavizar os dois lados: ease-in-out.
- **Ambiente em loop** → seno ease-in-out (sem costura).

| Padrão | Curva | Uso |
|---|---|---|
| Material Design 3 | (0.2, 0, 0, 1) | padrão em tela |
| MD3 Emphasized | (0.05, 0.7, 0.1, 1) | entradas, atenção |
| MD3 Accelerate | (0.3, 0, 1, 1) | saídas |
| Apple HIG | (0.25, 0.1, 0.25, 1) | padrão iOS |
| Flutuação suave | (0.4, 0, 0.2, 1) | ambiente, fundo — **a curva MiMi** |

**Material do que se move** (o frasco é vidro/rígido): rígido (metal, pedra) 1,2x de duração, 0% overshoot; fluido 1,5x, 5%; papel 1,0x, 3–5%; gás (fumaça, névoa) 2,0x, 0%.

### Preset de entrada nomeado + motion blur seletivo (reel, 23/12/2026, ordem do dono)

Método do Gabriel Beraldo (diretor criativo): o vídeo dele foi animado
pelo Claude seguindo regras salvas como estilo permanente — o mesmo
princípio da casa (estilo como regra, sem copiar a peça). Incorporado
como preset nomeado, sem substituir a curva assinatura:

- **Preset "entrada 0,5s":** entradas de elemento (texto, card, lista,
 gráfico de apoio) com `cubic-bezier(0.22, 1, 0.36, 1)` em **0,5 s
 fixos**, desacelerando até pousar. É a variante de entrada rápida da
 família ease-out; a curva assinatura (0.4, 0, 0.2, 1) continua
 mandando no movimento ambiente e no herói. Em HyperFrames/GSAP:
 `ease: "cubic-bezier(0.22, 1, 0.36, 1)"` ou equivalente
 `power3.out` com duração 0.5; em Remotion, `Easing.bezier(0.22, 1,
 0.36, 1)`.
- **Stagger do preset: 100 ms** entre um elemento e o próximo (o topo
 da faixa padrão do §6), total sempre abaixo de 500 ms.
- **Motion blur seletivo:** blur de movimento **só no que passa
 rápido** (elemento que atravessa a tela, corte com deslocamento,
 lista que entra em cascata). Nunca no frasco, nunca no rosto da
 Fabiana, nunca em movimento lento — blur em peça Premium parada
 lê como erro de render e fere a Regra nº 4. Em FFmpeg, o efeito é
 do elemento animado (ex.: `tmix`/blur direcional na camada), não
 da cena inteira.
- **Som só da nossa pasta:** efeito sonoro entra só se existir na
 pasta de sons da MiMi e for o certo para a cena; se não tiver,
 fica sem som. Nunca baixar efeito genérico para preencher —
 silêncio limpo é melhor que som errado (combina com o Passos da
 Moça dos Perfumes, narração manda).
- Fontes citadas no reel (Bebas Neue, Inter, Space Grotesk,
 Playfair Display, Montserrat, livres no Google Fonts) são
 referência; a MiMi usa as fontes da marca, sem trocar por reel.

### Regra de ouro
**Nunca linear para movimento espacial** — sempre curva de easing nomeada pela intenção (frear ao pousar = ease-out; sair ganhando velocidade = ease-in; quicar/overshoot = só micro-feedback de UI da loja, **nunca** em vídeo, frasco ou peça Premium — reel, 15/12/2026: o "quica" das skills oficiais do GSAP, MIT, fica no site via `animacao-gsap`; em reel manda a Regra nº 4, overshoot 0%). **Nunca só opacidade** numa mudança importante — combinar com posição ou escala. Teste anti-robô antes de entregar: se o elemento começa e para na mesma velocidade, ou pousa sem desacelerar, o easing está errado — corrigir a curva, não a duração.

## 5. Escolha de propriedade

| Objetivo | Primária | Secundárias |
|---|---|---|
| Entrada/saída | posição | opacidade, escala |
| Ênfase/atenção | escala | rotação sutil, pulso de opacidade |
| Mudança de estado | opacidade, cor | escala (feedback de pressão) |
| Direção/fluxo | posição | rotação (segue o caminho) |
| Profundidade | escala + sombra | posição (paralaxe) |
| Sucesso | escala (pop) | cor, desenho do check |
| Erro/alerta | posição (shake) | cor — **não usar shake em peça MiMi salvo erro real de formulário** |

Limiar de simplicidade: 1 propriedade = direto; 2 = polido; 3+ = potencialmente excessivo.

## 6. Coreografia (vários elementos)

- **Herói primeiro:** o frasco entra primeiro ou com mais destaque; os demais entram da mesma direção (consistência espacial).
- **Contramovimento:** herói vai para a direita → ambiente vai para a esquerda a 20–30% da velocidade.
- **Regra de 1/3 (distância):** nenhum movimento percorre mais de 1/3 da tela sem um keyframe intermediário.
- **Regra de 1/3 (elementos):** com 3+ elementos, no máximo 1/3 em movimento ativo ao mesmo tempo.
- **Stagger:** micro-cascata 20–40 ms (< 200 ms total); padrão 50–100 ms (< 400 ms); dramático 100–200 ms (< 600 ms). **Total do stagger sempre abaixo de 500 ms.**

## 7. Emoção → movimento (mapa MiMi)

| Emoção da peça | Caráter | Trajetória | Easing | Duração |
|---|---|---|---|---|
| Elegância (padrão MiMi) | lento, controlado | arcos longos | (0.4,0,0.2,1) | 400–700 ms |
| Calma | suave, fluindo | curvas suaves | seno ease-in-out | 500–1000 ms |
| Desejo/surpresa | súbito, expandindo | radial para fora | ease-out-expo | 150–300 ms |
| Alegria (só se o dono pedir) | saltitante, arcos | curvo, para cima | ease-out-back | 200–400 ms |

**Trajetória como linguagem:** angular = tenso; curvo = amigável; diagonal = intencional; vertical = crescimento/peso; horizontal = progresso.

## 8. Padrões prontos (receitas)

### Entrada de card de perfume (Premium)
1. Começa 20 px abaixo do alvo, opacidade 0.
2. Trajetória com leve curva (10 px de desvio em X no meio).
3. Easing ease-out-cubic (desaceleração).
4. Sombra chega 50 ms depois do card.
5. Conteúdo aparece 100 ms depois do card pousar.
6. Os outros cards escurecem para 80% (staging).

### Pressão de botão (loja)
1. Antecipação: escala 0,97 (50 ms, ease-out).
2. Assentamento: volta a 1,0 com spring suave (200 ms).
3. Secundário: sombra encolhe na pressão.
4. Total: ~150 ms de pressão + 200 ms de assentamento. Sem bounce.

### Sucesso (compra / envio)
1. Primária: pop de escala com ease-out-back (a única exceção com overshoot na MiMi).
2. Secundária: check desenhado.
3. Total: 300–400 ms.

## 9. Regra 4 aplicada ao motion (vídeo — inegociável)

Os princípios acima valem para **UI/web**. Em **vídeo** (reel, story, stop motion), a Regra 4 do QC manda por cima:

- **Dinâmico sim, balançando não:** movimento deliberado, contínuo, numa direção só, definido no roteiro.
- **Limites:** deriva total ≤ 32 px OU zoom ≤ 5% no filme todo; nunca zoom-out; nunca vai-e-vem lateral; nunca tremor/jitter; nunca pulo de enquadramento no corte; o movimento não reinicia na troca de cena.
- **Velocidade padrão: 0.75x.**
- **Animação dos elementos, quadro parado:** o quadro inteiro nunca balança; quem se mexe são os elementos dentro dele (frasco/caixa como camadas da foto real, spray, pétalas, luz) — camadas são os próprios pixels da foto real, nada gerado de fora (Regra 0).
- **Planos de filme permitidos:** geral → médio → próximo → close, com o frasco ANCORADO no mesmo lugar da tela; o corte lê como "a câmera chegou mais perto".
- **One-take (transição é movimento, não corte):** desenhar um caminho contínuo único ligando as cenas do storyboard — a câmera/deriva atravessa a troca de cena sem parar, sem voltar e sem reiniciar; elemento de apoio entra pelo mesmo caminho. É isso que segura retenção até o fim, não efeito novo a cada cena. One-take não autoriza balanço, vai-e-vem nem zoom-out: o caminho continua numa direção só, dentro dos limites acima, e Girl Zoom In segue exceção nomeada, não padrão.
- Em vídeo, as durações da tabela do §4 NÃO se aplicam — cada cena dura 2–4 s a 0.75x; o que vale é a continuidade do movimento, não a velocidade de UI.

## 10. Diagnóstico rápido

| Problema | Causa provável | Correção |
|---|---|---|
| Parece robótico | easing linear ou sem arco | curva de easing + trajetória em arco |
| Parece lento | duração longa demais para o elemento | tabela de duração, ease-out |
| Parece barato/plano | faltam secundária + ambiente | sombra em movimento + vida de fundo |
| Distrai demais | elementos demais se mexendo | regra de 1/3, reduzir amplitude |
| Sem personalidade | easing genérico em tudo | arquétipo Premium consistente |
| Retenção cai na troca de cena | corte reinicia movimento/atenção | one-take: caminho contínuo atravessando a cena (§9) |
| Gráfico de apoio caro ou "cara de IA" | crédito de imagem gasto em ícone/fundo | desenhar apoio em código (§2.9); foto real só para o perfume |
| Movimento fora da fala/da batida | sincronia não escolhida | fixar fonte (palavra × beat) no storyboard (§2.2) |

## 11. O que ficou de fora da fonte (e por quê)

- **Creator MCP (exportar MP4/GIF/WebM/dotLottie/Lottie JSON):** NÃO conectar — servidor remoto de terceiro receberia briefs da MiMi. Renderização é local (`video-remotion`, `stop-motion`, ffmpeg).
- **Framer Motion / Lottie / Spring como sistemas:** a skill é agnóstica — os princípios valem para qualquer sistema; a execução MiMi é GSAP (web) ou Remotion/stop-motion (vídeo).
- **Padrões de loading/erro de app genérico:** só entram na loja quando houver tela real que precise; o shake de erro não é padrão de peça MiMi.
- **12 princípios Disney completos:** aplicados por referência (antecipação, follow-through, staging, arco) — o detalhamento teórico ficou fora; o que vale são as receitas dos §8–§9 e as tabelas.
- **Listas de repos de motion de post:** não instalar por lista. O que a lista tinha de útil já é rota da casa por função — ffmpeg (entrega), Whisper com timestamp por palavra (legenda/sincronia, `reels-cortes-legendas`), Remotion/HyperFrames (execução), Openverse (áudio/imagem CC com licença conferida item a item, `busca-imagens-banco`), Blender (`blender-3d`). Repo obscuro sem licença clara ou sem código lido (comentários do próprio post prompt escondido/desvio de dado) só entra pela auditoria de `ferramentas-ia`; "copiar animação quadro a quadro" de terceiro é referência de estudo, nunca peça da MiMi nem atalho sobre foto de perfume.

## Ver também / Combina com

- [video-remotion](../video-remotion/SKILL.md) — rota de execução em vídeo: os princípios (curva assinatura, Regra 4, deriva ≤ 32 px) viram `interpolate` na composição Remotion.
- [animacao-gsap](../animacao-gsap/SKILL.md) — rota de execução na web: a personalidade Premium vira tweens e ScrollTrigger na landing e nas páginas da loja.
- [stop-motion](../stop-motion/SKILL.md) — rota de execução em filme: a Regra 4 (dinâmico sim, balançando não) e a animação de elementos com o quadro parado seguem estes princípios.
- [blender-3d](../blender-3d/SKILL.md) — rota de execução em 3D: câmera e turntable em movimento contínuo, numa direção só, dentro da Regra 4.
- [reels-transicoes](../reels-transicoes/SKILL.md) — as transições Ken Burns e xfade com easing do reel seguem a Regra 4 e as curvas de easing desta skill.
- [edicao-video](../edicao-video/SKILL.md) — as montagens usam motion graphics leves, transições e rampas de velocidade, que seguem estes princípios de timing, easing e Regra 4.
- [qc](../qc/SKILL.md) — a Regra nº 4 do QC (movimento em vídeo) é a versão inegociável destes princípios para reels, stories e stop motion.

## Enriquecimento operacional (13/12/2026)

### Decidir o movimento antes de executar em qualquer rota
1. Ordem de decisão do §2 preenchida por escrito: storyboard aprovado (cenas, narração, cortes), fonte de sincronia, emoção, Premium, propriedade primária, duração, easing, herói (frasco), camadas secundária+ambiente, regras de 1/3 e caminho one-take. Sem isso, não abrir Remotion/GSAP/stop-motion.
2. Curva assinatura (0.4, 0, 0.2, 1) em 80% das animações, overshoot 0%, entrada 20px abaixo + fade desacelerando; bouncy/playful só com pedido expresso do dono.
3. Em vídeo, Regra 4 manda por cima das tabelas de UI: deriva ≤32px ou zoom ≤5%, uma direção só, sem vai-e-vem/tremor/zoom-out, cena de 2–4s a 0.75x. Exceções nomeadas de movimento (ex.: Girl Zoom In) vivem nas regras donas e não se estendem por analogia.
4. Diagnosticar pelo sintoma (§10) antes de mexer: robótico = easing/arco, plano = camada faltando, distrai = amplitude/elementos demais. Corrigir 1 variável por vez e rever no tamanho real da peça.

### Exemplo da casa
Entrada de card de Lattafa Khamrah Dukhan (100ml, R$375, em estoque — conferir catálogo) em reel: frasco herói entra primeiro com a curva assinatura, sombra 50ms depois, conteúdo 100ms após pousar, pétala ambiente sutil sem roubar foco — e nada disso vira balanço do quadro.

### Erros a evitar
- Linear em movimento espacial, só opacidade em mudança importante, stagger total ≥500ms, shake como enfeite.
- Conectar Creator MCP remoto ou mandar brief para servidor de terceiro; renderizar aqui (execução é da rota dona).

### Aceite
Decisão de movimento registrada (emoção, curva, duração, camadas), Regra 4 conferida, execução entregue à skill dona.

## Método motion dos repos 09/10/11/14 (auditados 14/12/2026)

Só método reescrito; nenhum studio/MCP/pacote instalado. Tudo filtrado pela Regra 4 (sem balanço/tremor, 0.75x, Girl Zoom exceção) e Regra 0 (nunca texto sobre a foto do perfume).
- **Princípios de motion auditados:** princípios de animação/easing e direção de arte como reforço; gráfico de apoio cronometrado palavra a palavra sobre a Fabiana falando, longe do rosto, entrando/saindo com a fala; lower-thirds/kinetic typography só fora da foto.
- **Barty-Bart/motion-graphics (MIT):** B-roll gráfico sincronizado à transcrição (beats por palavra); SFX medidos e travados no beat com licenças documentadas; formato curto 12–20s de tipografia cinética no beat adaptável a lançamento, removendo tremor/balanço. Máscara SAM2 só como QC, nunca recortar perfume p/ colar em fundo (Regra 2) e pesada demais p/ rotina.
- **mattypark/Motion-graphics-skill (sem licença):** gates roteiro → storyboard → preview → render; contact sheet do trecho antes do render cheio.
- **heygen-com/hyperframes (Apache-2.0, já nosso):** método reverse-any-video (reconstruir referência frame a frame como projeto editável) como referência de análise; catálogo de blocos (transições/kinetic/captions) só após destrave do render; render é etapa cara (mais lento dos testados na lista 15) — preview sempre antes. Auth/share/cloud HeyGen não usar, só CLI local.
- **lumtekvn/lumreels (MIT, auditado 14/12, não instalado):** estilo como arquivo de texto (paleta/fontes/layout/timing beat a beat) e frame como função pura do tempo, com preview conferido antes do render — método registrado em `edicao-video`. Render exige Chrome, bloqueado nesta VM igual ao HyperFrames.

## Qualidade semana 1 — lote e QA de movimento (o dono, 15/12/2026)

Procedimento dono em `edicao-video` §6 (preset fechado + storyboard em
lote com a grade, QA assistindo o vídeo inteiro, correção por trecho,
registro em `qc/qualidade/registro-pecas.csv`). Nesta skill, o que o QA
inteiro confere do movimento: caminho one-take contínuo numa direção só,
sem balanço/tremor/vai-e-vem/zoom-out (Regra nº 4, 0,75x; Girl Zoom In só
onde o storyboard nomeou), easing/overshoot do §2, sincronia na fonte
escolhida (palavra × batida), últimos 0,4s sem flash e loop sem salto.
Defeito de movimento corrige-se por trecho (`edicao-video` §6.3) mexendo
numa variável por vez; 3 rodadas no mesmo trecho = rever storyboard/preset.

## Seis animações de post (adaptado de , 17/12/2026)

Método reescrito, sem copiar prompts nem o funil pago do post. Tudo com as
rotas da casa (HyperFrames/GSAP/Remotion/Python), sem chave nem custo novo,
filtrado por Regra 0 (nunca texto sobre a foto do perfume), Regra 2 (nada
colado) e Regra 4 (contínuo, uma direção, 0,75x):

1. **Texto cinético palavra a palavra** — frase entra termo a termo no tile
 de texto, sincronizada à narração quando houver. Já era nosso via
 kinetic typography; aqui vira formato nomeado p/ hook de reel/story.
2. **Gradiente mesh vivo** — fundo 60-30-10 com manchas de cor da paleta
 derivando devagar atrás do tile; nunca atrás da foto colada. Alternativa
 ao fundo fixo do Tweet quando o formato pede movimento.
3. **Mask reveal** — texto ou tile revelado por máscara que desliza numa
 direção só. Na foto do perfume, só revelar a cena inteira integrada,
 nunca recortar o frasco (Regra 2).
4. **Contador numérico** — número sobe até o valor final (preço, ml, horas
 de fixação) sempre com valor do catálogo; sem estoque, sem contador de
 preço. GSAP já cobre no site; no vídeo, HyperFrames/Remotion.
5. **Brilho passando no logo** — shine varre a marca MiMi no fechamento,
 uma passada, sem loop piscante. Logo da casa (`marca-mimi`), nunca
 frasco gerado.
6. **Parallax 2.5D** — camadas da foto real com deslocamento leve e
 contínuo; é o nosso filme em camadas/Girl Zoom In com outro nome.
 Profundidade inventada que deforme o frasco reprova no QC.

Uso: escolher UMA por peça, registrar no storyboard do lote
(`edicao-video` §6) e no POSTADOS; não empilhar as seis.

## Corte rápido dinâmico — estilo Khamrah v3 aprovado (25/12/2026 13:15)

Faceta de movimento da aprovação registrada em `edicao-video`
(§ Estilo Khamrah v3) — aqui só o que é motion, sem duplicar:

- **Corte seco rápido é permitido e aprovado:** a dinâmica vem do
 ritmo dos cortes casados com a narrativa (virada de fala/beat), não
 de mexer o quadro. Isso não revoga a Regra nº 4 (§9): dentro de
 cada plano, movimento contínuo numa direção só, sem balanço,
 vai-e-vem, tremor ou zoom-out; o corte troca o plano, não reinicia
 um balanço.
- **Som marca a transição:** whoosh/sweep/pop aprovados da pasta
 `sons-mimi` pontuam o corte (registro dono em `edicao-video` e no
 README da pasta); o movimento visual continua contido — quem acelera
 é a montagem, não a câmera.
- **Alternar os sons (o dono, 25/12/2026 16:00):** conjunto e ordem de
 sons de transição mudam por perfume/peça, casados com o clima dela —
 nunca a mesma sequência em peças vizinhas nem a da referência; regra
 completa e registro dos conjuntos em `edicao-video` (§ Estilo
 Khamrah v3) e no README de `qc/sons-mimi/`.
- **Velocidade da montagem 0,85 (o dono, 25/12/2026 16:19):** neste
 estilo de cortes, transição + narração + sons juntos a **0,85x**,
 padrão definido comparando 0,75 × 0,85 no Feliz Natal Chants.
 Registro dono em `edicao-video` (§ Estilo Khamrah v3). Não confundir
 com a Regra nº 4 do plano/câmera (0,75x, sem balanço), que segue.

## Vox camadas — palavra gigante atrás do frasco

Método adaptado, sem copiar texto/arte da fonte. Formato editorial
em camadas, distinto do padrão J'adore (não substitui):

1. **Fundo preto com pontinhos** (grade de pontos cinza, parada —
 é o chão que dá a sensação de profundidade).
2. **Palavra gigante em cor** atrás do produto: 1 palavra por
 quadro, nota do catálogo ou verbo de efeito honesto (CANELA,
 TÂMARA, BAUNILHA, FICA), cor da família do perfume, sangrando
 nas bordas. Palavra longa encolhe até caber — letra cortada
 que some a palavra reprova no zoom.
3. **Foto real recortada como camada** na frente da palavra
 (rembg isnet, `tools/bg-remove-venv`), frasco+caixa fiéis,
 rótulo legível, proporção natural (frasco nunca gigante),
 sombra de contato suave. Recorte é camada editorial deste
 formato nomeado — não vira licença para colar frasco em
 cenário fingido (Regra 2 segue nos outros formatos).
4. **Texto branco pequeno** no topo, 1–2 linhas, é a frase da
 narração daquele quadro; sem preço em tela/fala, legenda
 2 versões, notas/fixação só do catálogo.
5. **Câmera atravessa as camadas:** palavra cresce e passa pela
 câmera, frasco cresce menos (parallax), pontinhos quase
 parados. Cada camada **entra rápido e freia** (preset
 entrada 0,5s, ease-out forte, motion blur seletivo no
 elemento rápido). Sem balanço/vai-e-vem (Regra 4); cortes
 entre quadros no ritmo da narração guia 0,85x, sons
 alternados (`sons-mimi`).
6. **4 quadros parados antes de animar:** stills 1080x1920
 aprovados no zoom 100% (recorte, rótulo, palavra, texto)
 antes de qualquer render — storyboard-first da casa.

Teste: Khamrah Dukhan 27/12, `qc/gerados/vox-camadas-khamrah-27-12/`
(quadro-01..04, contato, roteiro, legenda 2 versões), qc_check
APROVADO 0 falhas (aviso fundo preto é o formato), EXIF MiMi.
Hooks G227–G229 em `ganchos-virais`.

**Riqueza obrigatória (QC 27/12):** Vox/capa "interessante mas
simples" reprova. Cada quadro nasce rico: camadas com notas do
catálogo em cena, profundidade, luz/reflexo, textura e tipografia
caprichada; apresentação do frasco é item próprio — entrada,
destaque, base apoiada, proporção natural sem gigante (dono:
`qc` itens 10–11). Enriquecer os stills antes de animar; animação
não salva still pobre.

## Capa/arte animada curta

Método adaptado, sem copiar arte/texto e **descartando o funil
"comenta Anima"** (proibido na MiMi). Capa estática ganha vida com
movimento contido, não com efeito novo:

1. **Formato:** 1080x1920, 3–5s, loopável, serve de abertura de
 reel/story ou capa animada; capa estática separada com EXIF
 MiMi lido de volta continua obrigatória.
2. **Movimento (Regra 4):** uma direção só, sem balanço/vai-e-vem/
 tremor. Receitas: título entra 20px abaixo + fade desacelerando
 (stagger 80–100ms por linha), palavra gigante atrás deriva
 ≤32px, frasco foto real assenta 14–18px e ancora com sombra de
 contato crescendo, zoom contínuo ≤3–5%, uma passada de luz
 suave. Câmera/plano a **0,75x**; se virar montagem de cortes
 com narração/sons, aí é **0,85x** (estilo Khamrah v3).
3. **Foto real sempre:** frasco+caixa fiéis, proporção natural
 (nunca gigante), apoiado com sombra — base flutuando reprova
 no zoom 100% (defeito pego e corrigido no teste). Texto só em
 cima, sem preço em tela, legenda 2 versões.
4. **QC:** frames início/meio/fim + zoom 100% base/rótulo/texto,
 `qc_check.py` na capa, vídeo leve faststart.

Teste: Khamrah Dukhan 27/12,
`qc/gerados/capa-animada-khamrah-27-12/` (capa-animada.mp4 4s
1080x1920 319KB faststart, capa.jpg APROVADO 0 falhas).

## Documentário MiMi — 4 estilos (27/12)

Tema vira vídeo documentário curto num de 4 estilos visuais, método
próprio sem copiar arte/texto de terceiros e sem funil de comentário:

1. **Argila** — cenário/camadas com textura de argila e notas do
 catálogo em cena; o frasco continua foto real integrada, nunca
 frasco modelado de argila (parecido reprova).
2. **Papel rasgado** — camadas rasgadas que se movem, foto real do
 frasco apoiada entre as camadas, sombra de contato.
3. **Mapa/mural** — rotas, pontos e colunas de jornal desenhados da
 casa, palavra gigante atrás, câmera atravessa camadas (ver Vox).
4. **Ficha viva** — tipografia e dados do catálogo (notas por andar,
 ml, fixação) como cena; número só real do catálogo.

Fluxo: stills dos estilos primeiro, batalha das duas Muses com QC
zoom 100% comparando as versões, enriquece o simples, só depois
anima o vencedor (cortes/narração/sons 0,85x, sons alternados,
narração guia declarada). Sem preço em tela/fala, legenda 2 versões,
assinatura e EXIF MiMi com @maison.demimi. Teste Khamrah Dukhan
27/12 em `qc/gerados/doc-estilos-mimi-27-12/`.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
