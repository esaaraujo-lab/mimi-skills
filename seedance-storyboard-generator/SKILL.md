---
name: seedance-storyboard-generator
description: Gerador profissional de roteiros de vídeo com IA e storyboards (分镜) para a plataforma Seedance 2.0. Use quando o usuário pedir: (1) converter artigo/história em roteiro de vídeo, (2) gerar prompts de storyboard (分镜) para o Seedance 2.0, (3) planejar uma série de vídeo com IA em vários episódios, (4) criar prompts de geração de personagens/cenários/props para modelos de imagem como GPT-Image-2, Seedream, Nano Banana Pro etc. A entrada pode ser um romance completo, um artigo ou um esboço curto de história. A saída inclui o roteiro (剧本) completo em formato de roteiro padrão (△ descrição de planos + falas + OS/VO + flashback + legendas), a divisão em episódios, os prompts de geração de assets (素材) e o roteiro de storyboard (分镜脚本) no formato do Seedance 2.0. Suporta o fluxo de trabalho "文-资-视-剪" (texto-assets-vídeo-edição), cobrindo todo o processo de criação do roteiro, construção de assets, geração de vídeo, otimização de storyboard e design sonoro.
---

# Gerador de storyboard (分镜) do Seedance

Sistema profissional de geração de roteiros e storyboards (分镜) com IA, para criar séries de vídeo com IA na plataforma Seedance 2.0.

## Fluxo de trabalho principal: 文-资-视-剪

Sistema de produção de microdramas (短剧) com IA de nova geração, que substitui o fluxo tradicional "文图视音剪" (texto-imagem-vídeo-áudio-edição):

| Etapa | Conteúdo central | Função |
|------|----------|------|
| **文** | Criação do roteiro (剧本) e decomposição em storyboard (分镜) | Fornece o blueprint da história e o desenho de execução |
| **资** | Biblioteca de assets (素材) de personagens/cenários/props | Garante a estabilidade e a consistência do filme final |
| **视** | Vídeo gerado direto, multimodal | Geração dirigida por personagem + cenário + roteiro |
| **剪** | Edição de pós-produção e reparo das imagens | Completa a integração audiovisual final |

## Fluxo de trabalho

Converta o material de origem em um roteiro de vídeo pronto para produção seguindo o fluxo na ordem abaixo:

### 1. Analisar a entrada

**Determinar o tipo de entrada:**
- **Texto completo**: romance/artigo completo que precisa de adaptação e divisão em episódios
- **Esboço (大纲)**: conceito curto de história que precisa de desenvolvimento completo de roteiro

**Extrair os elementos centrais:**
- Protagonista e personagens-chave
- Conflito central e arco narrativo
- Elementos de cenário/worldbuilding
- Enredos-chave e batidas emocionais
- Ganchos centrais (核心梗)/pontos de venda

Se a entrada for ambígua ou incompleta, faça perguntas de esclarecimento.

### 2. Confirmar os parâmetros de produção

**Perguntas básicas a fazer:**

1. **Estilo visual**: qual estilo visual? (realista/animação/pintura a tinta (水墨)/ficção científica/retrô/cinematográfico/outro)
2. **Duração**: tempo total de execução? (padrão: microdrama (短剧) 5 episódios × 15s ≈ 75s; série longa 20 episódios × 15s ≈ 5 minutos)
3. **Plataforma-alvo**: proporção da tela? (16:9 horizontal / 9:16 vertical / 2.35:1 cinemascope)
4. **Tom**: tom emocional geral? (épico/confortante/suspense/alegre/melancólico etc.)
5. **Gancho central (核心梗)**: qual é o ponto de venda em uma frase? (reviravolta mortal num beco sem saída/drama de vingança gratificante/boadoseiro e acolhedor/suspense e terror etc.)

Registre esses parâmetros e garanta sua aplicação consistente durante todo o processo.

### 3. Gerar a estrutura completa do roteiro (剧本)

**Importante: a saída deve seguir rigorosamente o formato abaixo, em conformidade com os padrões de qualidade de "好剧本.md".**

#### 3.0 Fórmula de criação de roteiros de microdrama (短剧)

**Fórmula da estrutura de cada episódio:** conflito logo na abertura + tensão emocional + revanches em etapas (阶段打脸) + gancho no final

Cada episódio tem 15 segundos, ritmo extremamente rápido; não há tempo para exposição de contexto morna — é preciso ir direto ao ponto.

**Template de prompt para a IA escrever o roteiro:**
```
Você é um roteirista profissional de microdramas (短剧). Ajude-me a criar um roteiro de microdrama do gênero 【gênero】.
A configuração da história é a seguinte: 【escreva o título do drama, gênero, número de episódios, protagonista, desejo central, vilão/obstáculo, worldbuilding/contexto, ideias de enredo já existentes】.

Siga a estrutura de três atos para instalar os ganchos, apresente diretamente o conflito central e capture a audiência. O ritmo deve ser rápido, a densidade de informação alta, com muitos momentos gratificantes (爽点), e cada episódio deve terminar deixando um novo gancho.

A abertura do primeiro episódio deve desenhar os "três segundos de ouro": por meio de uma imagem forte, uma fala forte, um conflito forte, um contraste forte ou uma suspensão forte, capturar imediatamente o olhar do espectador, sem exposição morna do contexto. O primeiro episódio também deve apresentar o worldbuilding, o desejo central do protagonista e lançar o conflito central o mais rápido possível. Cada episódio deve ter uma pequena reviravolta, resolver um conflito ou completar um ponto de enredo por episódio, deixando sempre um pequeno gancho. Pode-se acrescentar tramas secundárias para enriquecer o enredo, mas elas devem servir à trama principal.

Na virada para o fim do segundo ato, introduza uma grande reviravolta disruptiva; no terceiro ato, revele a verdade e dê um desfecho relativamente fechado para a história.

Primeiro produza "gancho em uma frase, sinopse da história, apresentação dos personagens principais, esboço por episódio". Depois que eu confirmar o esboço por episódio, escreva o roteiro formal episódio a episódio, no formato convencional de roteiro.

Mantenha o formato do roteiro formal simples e claro: primeiro escreva o número do episódio e os personagens que aparecem nele; depois, por cena, escreva "interior/exterior (内景/外景), local, horário"; em seguida, escreva as ações em imagem e as falas dos personagens. As falas seguem o formato "NomeDoPersonagem: fala" (人物名：台词). Recomenda-se cerca de 3 cenas por episódio, e o fim de cada episódio deve ter obrigatoriamente um gancho.
```

#### 3.1 Formato de saída da análise do roteiro (剧本)

```
# [标题] - 剧本

一、核心梗
[两字或短语核心卖点，如：绝境反杀、经典武侠、复仇爽剧]

二、故事梗概
故事背景：[时代、地点、初始处境]
开场冲突：[打破现状的事件，触发冲突]
主角画像：[主角是谁，核心特质，当前状态]
主线事件：[关键情节推进 → 高潮 → 结局]
结局：[最终结果，人物转变]

三、一句话卖点
[带情绪的营销钩子，如：忍无可忍，无须再忍！风雪夜，豹子头林冲长枪出鞘，血溅山神庙！]

四、人物小传
[每个主要角色包含：]

**角色名**
视觉形象：[年龄、外貌细节、服装、关键视觉标记]
身份背景：[社会角色、背景、与主角关系]
核心标签：[2-4个性格标签，如：隐忍不发、悲情英雄、杀神降临]
性格特点：[详细性格描述，弧光转变]
金句：[最能代表角色的台词]

五、剧本大纲
前期（起）：[建立世界观、主角、现状]
中期（承/转）：[冲突发展、复杂化、转折点]
后期（高潮）：[高潮、对抗、情感巅峰]
尾声（收尾）：[结局、余波、主题升华]

六、剧本正文
```

#### 3.2 Formato de saída do corpo do roteiro (por episódio)

**Crucial: cada episódio deve usar rigorosamente o formato a seguir:**

```
第X集
X-X [日/夜] [内/外] [场景名称]
道具：[关键道具列表]
出场人物：[出场角色列表]

△ 【空镜/开场镜头】[详细镜头描述，含运镜、构图、光影、氛围]
△ [镜头2描述，含具体运镜：推/拉/摇/移/跟/环绕/升降/特写/远景]
△ [镜头3描述 - 逐拍继续]
角色名（内心独白）：[内心独白内容]
△ [反应镜头描述]
角色名（对白/动作描述）：[对白内容]
△ [动作/序列描述]
【字幕：xxx】[需要字幕时添加]
△ [场景继续]
△ 【闪回】[闪回场景描述]
[闪回内容，用△镜头描述]
【闪回结束】
△ [回到现实，反应镜头]
角色名（画外音）：[人物不在画面中的画外音]
△ [高潮动作序列]
△ 【空镜】[结尾氛围镜头]
【字幕：xxx】
```

**Regras de formato do roteiro:**

1. **Cada plano (镜头) começa com `△ `** (triângulo + espaço)
2. **A linguagem de plano deve ser específica:**
   - Enquadramento (景别): 远景/全景/中景/近景/特写/大特写 (plano geral/plano aberto/plano médio/plano próximo/close/close extremo)
   - Movimento de câmera (运镜): 推镜头/拉镜头/摇镜头/移镜头/跟镜头/环绕镜头/升降镜头/希区柯克变焦/一镜到底/手持晃动 (aproximar/afastar/pan/travelling/seguir/órbita/grua/zoom de Hitchcock/plano-sequência/tremido na mão)
   - Combinações: `中景推近` (plano médio aproximando)、`特写环绕` (close em órbita)、`远景俯拍` (plano geral em picado)、`快速推近` (aproximação rápida)、`缓慢拉远` (afastamento lento)

3. **Anotações de fala:**
   - `角色名（内心独白）` (monólogo interno) - pensamentos internos do personagem; ele aparece na imagem, mas a boca não se move
   - `角色名（画外音）` (voz off) - o personagem não está na imagem atual; a voz vem de fora do quadro
   - `角色名（惊/怒/喜）` (surpreso/irritado/alegre) - fala com emoção
   - `角色名` - fala normal

4. **Elementos especiais:**
   - `【空镜】` (plano vazio) - plano de atmosfera/estabelecimento sem personagens
   - `【闪回】` (flashback) / `【闪回结束】` (fim do flashback) - sequência de flashback
   - `【字幕：xxx】` (legenda) - texto/título na tela

5. **Formato da descrição de ações:**
   - Use `→` para ações em sequência: `林冲一枪刺穿差拨胸膛 → 鲜血喷溅 → 雪地染红` (Lin Chong perfura o peito do guarda com uma lança → sangue espirra → a neve fica tingida de vermelho)
   - Use linguagem emocional: `杀气冲天` (aura assassina que chega ao céu)、`眼中怒火燃烧` (fúria ardendo nos olhos)、`浑身颤抖` (corpo todo tremendo)

6. **Detalhes sensoriais:**
   - Visual: cores, luz e sombra, composição, atmosfera
   - Auditivo: descrições de som integradas ao plano
   - Tátil: frio, dor, texturas

### 4. Criar o plano de geração de assets (素材)

**Classificar e numerar todos os assets visuais:**

| Categoria | Prefixo | Exemplo | Descrição |
|----------|--------|---------|-------------|
| Personagens | C01-C99 | C01 林冲·正面全身 | Múltiplos ângulos por personagem |
| Cenários | S01-S99 | S01 沧州草料场·雪景 | Locais-chave |
| Props | P01-P99 | P01 长枪 | Itens importantes |

#### 4.1 Fluxo de trabalho de construção de assets

**Fluxo de trabalho:**
1. Extrair as informações dos personagens do roteiro/romance
2. Gerar, com um grande modelo de linguagem, as biografias estruturadas dos personagens (人物小传)
3. Destilar as palavras-chave visuais a partir das biografias
4. Organizar as palavras-chave visuais em prompts de pintura com IA (提示词)
5. Após iterar até uma imagem estável, complementar com a folha de três vistas (三视图)

#### 4.2 Regras de geração dos prompts de assets

**Template de prompt para extração das informações de personagens com apoio da IA:**
```
Leia e analise primeiro o seguinte roteiro de microdrama (短剧):

【cole aqui o roteiro completo】

---
Você é um designer profissional de imagens com IA e especialista em decomposição de assets visuais (素材) de microdramas.

Com base no roteiro que forneci, decomponha completamente todos os assets visuais que este drama precisa gerar e produza separadamente os prompts de geração de imagem com IA para 【assets de personagens (人物资产)】【assets de cenários (场景资产)】【assets de props (道具资产)】.

Requisito geral de estilo das imagens:
O estilo deve estar alinhado ao estilo visual escolhido pelo usuário na etapa 2 (realista/animação/pintura a tinta (水墨)/ficção científica/retrô/cinematográfico etc.). Personagens, figurinos, cenários e props devem corresponder à identidade dos personagens do roteiro, ao contexto histórico, ao ambiente geográfico, à classe social e à atmosfera do enredo.
```

**一、Requisitos dos assets de personagens (人物资产)**

Liste todos os personagens do roteiro que precisam de imagens e gere para cada personagem um prompt de imagem com IA em chinês (中文).

**Os prompts de personagens devem atender aos seguintes requisitos:**
1. Deve ser corpo inteiro, de frente, com fundo branco puro
2. Deve indicar explicitamente "corpo inteiro em pé" (全身站立), "vista frontal" (正面视角), "enquadramento completo da cabeça aos pés" (从头到脚完整入镜)
3. Deve incluir a descrição dos sapatos, para evitar imagens de meio corpo
4. O personagem não deve segurar nada
5. Mãos naturalmente soltas ao longo do corpo, postura ereta
6. O personagem não deve ter expressão alguma; expressão neutra
7. Deve descrever altura, tipo físico, idade, corte de cabelo, cor do cabelo, figurino, sapatos, formato do rosto e olhos
8. A imagem do personagem deve corresponder à sua etnia, ao contexto histórico, à identidade/profissão e às definições de adereços de cabelo e figurino
9. Personagens adultos devem usar, na medida do possível, proporção corporal próxima a 2:8 (二八身材比例), com aparência bonita, natural e fotogênica
10. Mesmo os vilões não devem ser desenhados feios ou extremos demais; preservando as características do personagem, torne a aparência atraente na medida do possível
11. Não incluir crianças ou idosos, a menos que o roteiro exija explicitamente

**Formato do prompt de personagem:**
```
【角色名】
角色定位：
AI 出图提示词：
```

**二、Requisitos dos assets de cenários (场景资产)**

Com base nos locais importantes que aparecem no roteiro, liste todos os cenários que precisam de imagens e gere um prompt de imagem com IA para cada cenário.

**Os prompts de cenários devem atender aos seguintes requisitos:**
1. Nenhum personagem pode aparecer no cenário
2. O estilo do cenário deve seguir o estilo visual escolhido pelo usuário na etapa 2, com textura de drama de cinema/TV
3. O cenário deve corresponder à época, região, classe social, atmosfera e função narrativa do roteiro
4. Para cada cenário importante, gere no mínimo três prompts:
   - Imagem do cenário em ângulo direto (正打)
   - Imagem do cenário em ângulo reverso (反打)
   - Imagem de plano geral lateral
5. Os ângulos direto/reverso devem ser desenhados conforme as posições prováveis dos personagens e a direção do diálogo, facilitando a referência futura de storyboard (分镜)
6. O plano geral lateral deve mostrar as relações espaciais completas, facilitando o entendimento das posições e da movimentação dos personagens
7. O cenário não deve conter textos, marcas d'água, pôsteres, silhuetas de pessoas ou elementos estranhos

**Formato do prompt de cenário:**
```
【场景名】
场景用途：
正打场景图提示词：
反打场景图提示词：
侧面全景图提示词：
```

**三、Requisitos dos assets de props (道具资产)**

Liste todos os props importantes do roteiro e gere para cada prop um prompt de imagem com IA em chinês (中文).

**Os prompts de props devem atender aos seguintes requisitos:**
1. Deve ter fundo branco puro
2. Nenhum personagem pode aparecer
3. Sem fundo de ambiente real
4. O prop deve ser exibido isoladamente, com o sujeito nítido
5. Forma, materiais, sensação de época e marcas de uso do prop devem corresponder às definições do roteiro
6. Se o prop estiver ligado a pistas do enredo, reviravoltas de identidade, suspense ou momentos gratificantes (爽点), expresse sua importância no prompt
7. Sem textos, marcas d'água ou ornamentos estranhos

**Formato do prompt de prop:**
```
【道具名】
道具用途：
AI 出图提示词：
```

**Formato do prompt de geração de assets:**
```
### [编号] — [名称]

[风格前缀]，[详细视觉描述（中文）]，[技术规格]

**风格前缀示例：**
- 中国水墨画风格混合动漫赛璐珞渲染
- 电影级写实风格，戏剧性光影
- 3D皮克斯风格动画渲染
- 科幻赛博朋克美学，霓虹灯光

**角色区分：** 为每个角色使用不同的配色方案和视觉标记，确保在所选艺术风格中能够识别。
```

**Formato de saída:** lista organizada com IDs únicos, pronta para copiar e colar no gerador de imagens.

#### 4.3 Assets de três vistas e quatro vistas dos personagens

Depois de definida a imagem de corpo inteiro de frente do personagem, é preciso gerar a folha de três vistas (三视图) do personagem (frente, perfil, costas) + close do rosto, ou seja, a "folha de quatro vistas" (四视图).

**Prompt da folha de quatro vistas:**
```
生成全身三视图以及一张面部特写。(最左边占满 1/3 的位置是超大的面部特写，右边 2/3 放正视图、侧视图、后视图，二八身材比例)，纯白背景。风格须与用户选择的视觉风格一致。
```

**Atenção:** o prompt deve descrever o estilo de pintura, senão as imagens podem acabar com estilos inconsistentes entre si.

#### 4.4 Recomendações de proporção das imagens

| Tipo de asset | Proporção recomendada | Resolução recomendada |
|----------|----------|------------|
| Corpo inteiro de frente do personagem | 9:16 | 2K |
| Folha de três/quatro vistas do personagem | 16:9 ou 21:9 | 2K |
| Imagem de cenário | 16:9 | 2K |
| Imagem de prop | 1:1 | 1K/2K |

#### 4.5 Problemas comuns no design de personagens

1. **Figurino inadequado**: dramas de época (古装剧) exigem atenção às características do hanfu de cada período histórico; dramas românticos de época (古偶剧) pendem para o vistoso e luxuoso; os de xianxia (仙侠) destacam o etéreo e onírico; os wuxia (武侠) exibem elegância solta e desembaraçada
2. **Proporções do personagem**: garantir corpo inteiro, evitar meio corpo, cuidar das proporções corporais, usar a proporção 2:8 (二八身材比例)
3. **Estética**: verificar reconhecibilidade na miniatura, simetria das expressões, harmonia das cores
4. **Outros problemas**: não segurar objetos, sem fundo, manter postura em pé

**É proibido usar diretamente o rosto de atores para produzir os vídeos**; a IA pode tomar o styling do ator como referência, mas jamais usar diretamente fotos de sua imagem.

### 5. Gerar o roteiro de storyboard (分镜脚本) do Seedance 2.0

#### 5.1 Geração dos prompts de storyboard do Seedance 2.0

**Gerar para cada episódio o seguinte conteúdo:**

**a. Lista de upload de assets (素材上传列表)**
```
| 上传位置 | 素材ID | 素材描述 |
| 图片1 | C01 | 林冲正面全身（角色一致性参考） |
| 图片2 | S01 | 草料场场景参考 |
```

**b. Prompt do Seedance (formato de linha do tempo, 时间轴格式, em chinês)**
```
[风格描述]，15秒，9:16竖屏，[整体氛围]

0-3秒：[场景建立] - [镜头运动]，[详细画面描述]，[氛围营造]

3-6秒：[主体引入/情节发展] - [镜头运动]，[具体动作]，[情绪表达]

6-9秒：[发展/冲突] - [镜头运动]，[关键动作]，[细节特写]

9-12秒：[高潮/转折] - [镜头运动]，[情绪爆发]，[视觉冲击]

12-15秒：[结尾/落版] - [镜头运动]，[最终画面]，[余韵]

【声音】只生成音效，不要生成音乐。不要生成任何字幕。[具体音效描述，如：脚步声、碎裂声、喘息声]

【参考】@图片1 [用途说明]，@图片2 [用途说明]，@图片3 [用途说明]...
```

**c. Descrição do último quadro (尾帧描述)**
- Registrar o conteúdo do último quadro, garantindo a continuidade com o episódio seguinte
- Incluir: sujeito, fundo, luz, composição, atmosfera

**Palavras-chave de movimento de câmera (运镜):** 推镜头/拉镜头/摇镜头/移镜头/跟镜头/环绕镜头/升降镜头/希区柯克变焦/一镜到底/手持晃动

**Emenda entre episódios (a partir do episódio 2):** comece o prompt com `将@视频1延长15s` e envie o episódio anterior como referência de vídeo.

**Para mais dicas de uso e templates do Seedance 2.0, consulte references/seedance-manual.md.**

#### 5.2 Técnicas de emenda de assets (素材)

1. **Revezamento por extração de quadros (抽帧接力)**: capturar como imagem o último quadro do vídeo anterior gerado e enviá-lo como imagem de referência do primeiro quadro do próximo vídeo
2. **Extensão de vídeo (视频延长)**: enviar o trecho anterior e pedir ao modelo, no prompt, que estenda o vídeo

#### 5.3 Soluções para as restrições de moderação de imagens de pessoas reais em plataformas como 即梦 (Jimeng)

Diante das restrições de moderação de fotos de pessoas reais em plataformas como 即梦, use os métodos abaixo:
- **Repintura parcial do rosto (局部面部转绘)**: usar o modelo de imagens para redesenhar o rosto, reduzindo o limiar de realismo
- **"Lavagem" da imagem dentro da própria plataforma (平台站内洗图)**: modificar levemente a imagem dentro da plataforma primeiro, para aumentar a confiança da plataforma
- **Malha no rosto (脸部加网格)**: adicionar uma malha de linhas topológicas geométricas sobre a região do rosto
- **Oclusão do rosto em close (脸部特写遮挡)**: cobrir parte do rosto com um pequeno quadro

#### 5.4 Otimização de storyboard (分镜)

**Para que servem as imagens de storyboard (分镜图):**
1. Reduzir a taxa de "gacha" do vídeo (抽卡率): para planos complexos e extremos, gerar primeiro a imagem de storyboard e só então rodar o fluxo imagem-para-vídeo
2. Remendo de fallback para planos defeituosos: otimizar via "extrair quadro → editar imagem → refazer imagem-para-vídeo"
3. Planos vazios e congelações emocionais: resolver imagens estáticas refinadas que os grandes modelos de vídeo têm dificuldade de gerar direto

**Ferramentas recomendadas para gerar e editar imagens:**
- Série Nano Banana
- GPT Image 2
- Série Seedream (modelos de imagem 即梦/豆包)
- LibTV (plataforma agregadora)

**Fórmula padrão do prompt de geração de imagem:**
```
【艺术风格/媒介】+【景别与视角】+【主体描述】+【环境场景】+【光影与色调】+【画质与质感修饰词】
```

**Template de prompt do roteiro de storyboard (分镜头脚本):**
```
Você é um editor de cinema sênior, diretor visual e designer de storyboard (分镜) de vídeo com IA. Com base no roteiro que forneci, decomponha-o em uma tabela de roteiro de storyboard (分镜头脚本) adequada para produção de vídeo com IA e gere diretamente, na última coluna da tabela, o prompt de desenho com IA de cada plano (分镜).

【Conteúdo do roteiro】
{cole aqui o roteiro}

## Requisitos de saída
Produza apenas uma tabela Markdown, sem explicações adicionais. As colunas da tabela são:
| 分镜号 | 景别 | 镜头运动 | 画面内容 | 台词 | 预估时长（秒） | 分镜出图提示词 |

## Regras de storyboard
1. Converter as descrições literárias do roteiro em linguagem de plano filmável; não usar descrições infilmáveis como "pensa consigo", "percebe", "de repente entende", "sente desespero"
2. Cada plano deve durar 2-5 segundos; a soma dos planos de cada episódio deve totalizar 13-15 segundos
3. Variar os enquadramentos, evitar enquadramentos iguais consecutivos; incluir ao menos uma mudança de enquadramento
4. As descrições de ação devem ser específicas e executáveis, usando → para ligar ações em sequência
5. Anotar nos diálogos a origem do som: fala presencial usa o formato "角色名说" (Personagem diz); pensamento interno usa "角色名内心独白" (monólogo interno); voz de fora do quadro usa "角色名画外音" (voz off)
6. Cenas de diálogo usam cobertura em ângulo direto/reverso (正反打), com cortes para planos de reação no meio de falas longas
7. Em trocas de cena ou viradas emocionais, usar plano vazio (空镜) com voz off como antecipação, elevando a sensação de cinema
8. Nos efeitos sonoros, escrever apenas sons de ambiente/ação bem definidos; omitir quando não houver som definido
9. Não gerar música, não gerar legendas
```

---

## Explicação dos formatos de saída

Este fluxo de trabalho produz os seguintes tipos de saída, relacionados entre si assim:

| Saída | Etapa | Formato | Uso |
|------|----------|------|------|
| **Corpo do roteiro (剧本正文)** | 文 (texto) | Formato de roteiro com △ por plano (seção 3.2) | Blueprint da história; base de todo o trabalho posterior |
| **Prompts de assets** | 资 (assets) | Formato de lista numerada (seção 4.2) | Gerar as imagens de personagens/cenários/props, usadas como material de referência na geração de vídeo |
| **Prompts de storyboard do Seedance** | 视 (vídeo) | Formato de linha do tempo (seção 5.1b) | Colar direto no Seedance 2.0 para gerar os trechos de vídeo |
| **Prompts de imagem dos planos (分镜出图提示词)** | 剪 (edição) | Formato de tabela (seção 5.4) | Ao otimizar/reparar planos defeituosos, gerar primeiro a imagem de storyboard e depois converter em vídeo |

**Fluxo de encadeamento:** corpo do roteiro (剧本正文) → extrair assets → gerar as imagens dos assets → gerar os prompts de storyboard do Seedance combinando roteiro + imagens dos assets → gerar o vídeo → se houver planos defeituosos, reparar com os prompts de imagem dos planos

---

## Lista final de entregas

Após completar todo o fluxo de trabalho, as seguintes entregas devem ser feitas:

1. **Roteiro completo** - contendo gancho central (核心梗), sinopse, biografias dos personagens (人物小传), esboço por episódio e corpo do roteiro (formato △ de planos)
2. **Lista de prompts de assets de personagens** - para cada personagem, o prompt de corpo inteiro de frente + o prompt da folha de quatro vistas (四视图)
3. **Lista de prompts de assets de cenários** - para cada cenário, os prompts de ângulo direto (正打)/reverso (反打)/plano geral lateral
4. **Lista de prompts de assets de props** - para cada prop, o prompt de exibição isolada
5. **Prompts de storyboard do Seedance 2.0** - um prompt em formato de linha do tempo por episódio, incluindo a lista de upload de assets e a descrição do último quadro (尾帧)
6. **Notas de emenda entre episódios** - descrição do último quadro de cada episódio, garantindo a continuidade do episódio seguinte

---

## Checklist de autoverificação de qualidade

Antes de finalizar todas as saídas, confirme item a item:

### Verificação de formato
- [ ] Cada plano começa com `△ `
- [ ] Os movimentos de câmera usam termos específicos (推/拉/摇/移/跟/环绕/升降 — aproximar/afastar/pan/travelling/seguir/órbita/grua)
- [ ] As falas estão corretamente anotadas (monólogo interno (内心独白)/voz off (画外音)/emoção)
- [ ] Inclui detalhes sensoriais (visual + auditivo + tátil)

### Verificação de conteúdo
- [ ] Cada episódio tem um arco emocional claro
- [ ] A emenda entre episódios é natural (último quadro (尾帧) → primeiro quadro)
- [ ] A personalidade dos personagens é consistente e evolui
- [ ] O conflito central é resolvido
- [ ] O tema é expresso

### Verificação técnica
- [ ] Cada episódio fica entre 13-15 segundos (3-7 planos)
- [ ] A descrição do último quadro (尾帧) é detalhada (cenário + imagem + luz + composição + atmosfera)
- [ ] O plano de cores está definido
- [ ] O design de efeitos sonoros está completo (gerar apenas efeitos sonoros, sem música, sem legendas)
- [ ] O estilo dos prompts de assets está alinhado ao estilo visual escolhido pelo usuário
- [ ] No prompt do Seedance, a parte 【声音】 (som) contém apenas efeitos sonoros, sem trilha

## Guia de uso (使用指南) detalhado
Para o guia de uso detalhado, consulte references/seedance-manual.md.