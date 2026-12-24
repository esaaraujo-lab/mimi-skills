# Fluxo de trabalho de produção de vídeo com IA

Fluxo completo de produção de vídeo com IA baseado em Skill + Seedance 2.0, focado em transformar romances e histórias em séries de vídeo em vários episódios. Funciona com comandos diretos em agentes como codex/workbuddy.

Método de instalação: peça a agentes como codex/workbuddy para instalar esta skill diretamente via comando: https://github.com/liangdabiao/Seedance2-Storyboard-Generator

Recomendo instalar também o 即梦 CLI (Jimeng CLI): https://jimeng.jianying.com/ai-tool/install?from_page=explore — combinando os dois você pode criar à vontade, fazer vibe video: basta falar para gerar e editar vídeos! Por exemplo:

> Use a skill Seedance para produzir um vídeo curto com a história: 孟母三迁 (as três mudanças da mãe de Mêncio), e use o 即梦 CLI diretamente para gerar imagens e vídeos

> Por favor, use o edge-tts para adicionar narração ao vídeo curto, com linguagem simples e acessível

> O terceiro e o quarto vídeo precisam de um vídeo de transição conectando os dois

> O plano de 30 segundos está errado; modifique para um plano longo (plano-sequência)


Este projeto foi baseado no artigo: 《用 Seedance 2.0 做了 20 集水墨漫剧，聊聊真实体验》("Fiz 20 episódios de drama em quadrinhos estilo pintura a tinta com Seedance 2.0 — a experiência real"), de 北极的树, publicado no 闲话AI. Agradecimentos ao autor.

Nova versão disponível! Edição de drama com atores reais: https://github.com/liangdabiao/seedance-storyboard-generator-realman

Skill 可灵超级动画 (Kling super animação): https://github.com/liangdabiao/kling-extreme-performance

Skill de atuação realista para atores humanos: https://github.com/liangdabiao/realistic-portrait-video

Atualização deste projeto com a bancada de trabalho DeepSeek Harness: https://github.com/liangdabiao/dsh-seedance-studio

Além disso, com base neste projeto, criei algumas versões em outros estilos para você experimentar:

Estilo 上美影 (Shanghai Animation Film Studio): https://github.com/liangdabiao/smy-seedance-storyboard

Estilo Lego Movie: https://github.com/liangdabiao/lego-cinematic-remix

Skill de vídeo em estilo pintura gongbi de estética Han (汉风工笔): https://github.com/liangdabiao/han-gongbi-seedance-storyboard

Destilação de estilos característicos e geração: https://github.com/liangdabiao/glm-image-skills

Se você quiser gerar vídeos de graça, sem pagar pelo Seedance e afins, recomendo este: https://github.com/liangdabiao/whiteboard-teacher-video

Com clonagem de voz por IA + modelos de geração de vídeo: vídeo e voz de pessoas reais. Gere com um clique, via IA, vídeos de apresentação por avatar digital (数字人), com sincronização labial e expressões faciais extremamente realistas:
https://github.com/liangdabiao/digital-human-koubo



## Sobre o projeto

Este projeto oferece um fluxo de trabalho completo de produção de vídeo com IA, automatizando o caminho da história até o filme final por meio de um trio de ferramentas:

- **Claude Code/Codex/workbuddy etc.** - criação do roteiro (剧本) e geração do roteiro de storyboard (分镜脚本)
- **GPT-Image-2, Seedream, Nana Banana Pro etc.** - geração de imagens de assets (素材图) de personagens, cenários e props (opcional usar outra IA de geração de imagens)
- **Seedance 2.0** - geração e extensão de vídeo

## Fluxo de trabalho

```
Definir o tema → Escrever o roteiro → Gerar as descrições de assets → Gerar imagens → Escrever o roteiro de storyboard → Gerar os vídeos episódio a episódio
```

### Passos detalhados

1. **Criação do roteiro (剧本)** - adaptar o material de origem para um roteiro em estrutura de quatro atos (起承转合: início, desenvolvimento, virada e conclusão)
2. **Planejamento de assets (素材规划)** - criar prompts de geração numerados para personagens (C), cenários (S) e props (P)
3. **Geração de imagens** - usar GPT-Image-2, Seedream, Nana Banana Pro etc. para gerar materiais visuais em estilo uniforme
4. **Roteiro de storyboard (分镜脚本)** - gerar prompts no formato de linha do tempo do Seedance 2.0 (时间轴格式)
5. **Geração de vídeo** - usar a função de extensão de vídeo (视频延长) para emendar os episódios sem cortes

## Estrutura do projeto

```
写剧本和分镜/
├── .claude/skills/seedance-storyboard-generator/  # skill de geração de roteiros de vídeo
├── docs/                           # documentação e material de referência
│   ├── 剧本和分镜.md                 # documento principal do fluxo de trabalho
│   ├── 流程.md                      # visão geral do fluxo
│   ├── structured-prompt.md        # manual de prompts do Seedance 2.0
│   └── 即梦 Seedance 2.0 使用手册.docx  # manual oficial da plataforma
├── 林冲项目/                        # projeto de exemplo: Lin Chong
│   ├── 林教头风雪山神庙_剧本.md     # roteiro completo
│   ├── 林教头风雪山神庙_素材清单.md # prompts de geração de assets
│   ├── 林教头风雪山神庙_E0X_分镜.md # roteiro de storyboard de cada episódio
│   └── 使用指南.md                  # guia de uso (使用指南) do projeto
├── 聂风项目/                        # projeto de exemplo: Nie Feng
├── 项链项目/                        # projeto de exemplo: O Colar
└── 素材/                            # imagens de assets geradas
```

## Convenções de nomenclatura de arquivos

| Tipo de arquivo | Formato de nome | Descrição |
|---------|---------|------|
| Roteiro (剧本) | `[标题]_剧本.md` | Roteiro completo em estrutura de quatro atos |
| Lista de assets (素材清单) | `[标题]_素材清单.md` | Prompts de geração de assets numerados |
| Roteiro de storyboard (分镜脚本) | `[标题]_E[集数]_分镜.md` | Roteiro de storyboard de um episódio |

## Convenções de numeração de assets

| Prefixo | Faixa de numeração | Tipo | Exemplo |
|------|---------|------|------|
| C | C01-C99 | Personagens (múltiplos ângulos) | C01 林冲·正面全身 |
| S | S01-S99 | Cenários/locais | S01 沧州草料场·雪景 |
| P | P01-P99 | Props/objetos | P01 长枪 |

## Formato de prompt do Seedance 2.0

Cada roteiro de storyboard contém três partes:

### 1. Lista de assets (素材清单)

```
| Slot de asset | Arquivo | Descrição |
|--------|------|------|
| 图片1 | C01 | Referência de personagem |
| 图片2 | S01 | Referência de cenário |
```

### 2. Prompt do Seedance (formato de linha do tempo, 时间轴格式)

```
水墨武侠风格，9:16竖屏，灰白墨黑色调

0-3秒画面：高空俯拍，场景建立
3-6秒画面：镜头推进，主体引入
6-9秒画面：情节发展，冲突展现
9-12秒画面：高潮时刻，情感爆发
12-15秒画面：结尾落版，氛围延续

【声音】配乐风格 + 音效 + 对白
【参考】@图片1 角色，@图片2 场景...
```

### 3. Descrição do último quadro (尾帧)

Registra a imagem do último quadro do episódio, usada para a emenda com o episódio seguinte.

## Extensão de vídeo (视频延长, encadeamento dos episódios)

A partir do episódio 2, use a função de extensão de vídeo para manter a continuidade:

1. Envie o vídeo do episódio anterior como @视频1
2. Adicione no início do prompt: `将@视频1延长15s`
3. Isso cria transições sem cortes entre os episódios

```
Abertura(gerada nova) → E1(gerada nova) → E2(extensão da E1) → E3(extensão da E2) → ...
```

## Consistência de estilo

Todos os prompts de geração de assets devem começar com um prefixo de estilo (风格前缀) unificado, por exemplo:

```
Chinese ink wash painting style mixed with anime cel-shading
```

O reconhecimento dos personagens é garantido por esquemas de cores e marcas visuais distintos.

## Limitações importantes

- **No máximo 9 imagens** por geração do Seedance 2.0
- **No máximo 3 vídeos** (duração total de 15 segundos) como referência
- **Palavras sensíveis (敏感词)** podem fazer a geração falhar (como "江湖人士" [gente do mundo marcial] etc.)
- **Edição de vídeo** tem capacidade limitada; a maioria das alterações exige gerar novamente
- **Aderência às instruções** pode ficar inconsistente em prompts complexos (300+ caracteres)

## Palavras-chave de movimento de câmera (运镜)

| Efeito | Palavras-chave |
|------|--------|
| Aproximar (push in) | 推镜头/缓慢推近/急速推进 |
| Afastar (pull out) | 拉镜头/逐渐拉远 |
| Panorâmica esquerda/direita | 左摇/右摇/横移 |
| Seguir | 跟随镜头/跟拍 |
| Orbital | 环绕镜头/360度旋转 |
| Subir/descer | 升镜头/降镜头/俯冲 |
| Efeitos especiais | 希区柯克变焦/一镜到底 |
| Câmera na mão | 手持晃动 |

## Como usar

Chame a skill personalizada para gerar o roteiro de vídeo:

```
❯ seedance   风云中聂风小时候的故事
```

A skill cuida de: análise da história, estrutura de roteiro em quatro atos, planejamento de assets e prompts no formato do Seedance 2.0.

## Documentação de referência

- `.claude/skills/seedance-storyboard-generator/SKILL.md` - definição da skill e fluxo de trabalho
- `.claude/skills/seedance-storyboard-generator/references/seedance-manual.md` - manual completo do Seedance 2.0
- `.claude/skills/seedance-storyboard-generator/references/故事转视频脚本-转换工具.md` - template de adaptação de histórias

## Projetos de exemplo

### Projeto Lin Chong (林冲项目)

Série de 5 episódios em estilo wuxia de pintura a tinta (水墨武侠), adaptada do capítulo "Lin Chong no Templo da Montanha sob a neve" (林冲风雪山神庙) do clássico À Margem da Água (《水浒传》):

- **Estilo**: wuxia em pintura a tinta chinesa
- **Episódios**: 5 episódios, 15 segundos cada
- **Arco emocional**: solidão e repressão → desconfiança e inquietação → calma antes da tempestade → choque e fúria → explosão heroica

### Projeto Nie Feng (聂风项目)

Série de vídeos adaptada do arco de Nie Feng em 风云 (Fung Wan).

### Projeto O Colar (项链项目)

Curta-metragem adaptado de O Colar (《项链》), de Maupassant.

## Perguntas frequentes

### Q: Como lidar com o problema de palavras sensíveis (敏感词)?

R: A plataforma Seedance não informa explicitamente qual palavra acionou o bloqueio. Recomenda-se investigar por busca binária: teste o prompt em segmentos e reduza o escopo progressivamente. Vá acumulando um banco de palavras sensíveis comuns e evite-as diretamente na geração.

### Q: Como garantir a consistência dos personagens?

R: Gere para cada personagem várias imagens de referência em ângulos e estados diferentes e, no roteiro de storyboard, indique explicitamente qual imagem usar como referência. Use um prefixo de estilo unificado.

### Q: E se a transição ficar pouco natural após a extensão do vídeo?

R: Adicione explicitamente uma instrução de transição no prompt, como "画面渐暗过渡，天色从夜晚转为清晨" (a tela escurece em transição e o céu passa da noite para a manhã).

## Contribuições

Relatos de problemas e sugestões de melhoria são bem-vindos.

## Licença

Distribuído sob a **GPL-3.0** — ver [`LICENSE`](../LICENSE) na raiz do monorepo. A autoria do conteúdo continua dos autores originais, que não haviam declarado licença upstream.
