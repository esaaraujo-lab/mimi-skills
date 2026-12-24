---
name: cinema-dna-21x9x3
description: Skill do tipo diretor para a fase preliminar de geração de imagens e vídeos com estética de cinema, da CINEMA DNA 梵想美学: transforma enredo ou imagem de referência em stills cinematográficos, storyboards (分镜) em tríptico/nove shots, movimentos de câmera e prompts de vídeo completos em chinês. Usado para estética de cinema, decupagem audiovisual, composição de direção, textura de filtro fílmico e design de estilo de cor. Cinematic image generation, storyboards, shot lists, AI directing, cinematography, film look and video-generation planning. A geração de imagem/vídeo exige backend disponível; quando se pedem apenas prompts, nenhuma mídia é gerada.
metadata:
  version: "3.2.3"
---

# CINEMA DNA 3.2｜Storyboards (分镜) cinematográficos e prompts de vídeo profissionais

A 3.2 incorporou ao skill original o fluxo de trabalho de prompts de imagem-para-vídeo do V3 independente, mantendo o nome de instalação, a fidelidade ao estilo visual original e as capacidades de quadro único, tríptico e nove shots. A atualização de versão não significa que os resultados gerados passem automaticamente; o vídeo real ainda depende de pedido do usuário e de um backend disponível.

## 0. Objetivo e escopo de aplicação

Fazer com que a estética de cinema venha da posição da câmera, das relações entre personagens e espaço, das ações visíveis, das fontes de luz reais e da edição entre shots — e não de adjetivos, filtros ou grão empilhado.

Somente quando o usuário não especifica o meio nem pede preservar o estilo visual das referências é que se assume por padrão textura de cinema live-action em locação. Ao especificar desenho à mão, animação, produto ou espaço comercial, obedecer às exigências correspondentes de meio e de ativos, sem julgar como falha o fato de “não ser live-action” ou “ser projeto de publicidade” em si. Título, pôster e sistema visual só são acrescentados quando o usuário pede.

Ordem de processamento: fatos de enredo e de ativos dados pelo usuário → continuidade e viabilidade espacial → shots e ações → estética. Os protocolos abaixo têm prioridade sobre batidas fixas, quotas de composição, isolamento de imagens de referência e limites de meio das referências de estilo antigas.

## 1. Definir primeiro a entrega, sem expandir a tarefa automaticamente

**Os prompts de vídeo usam por padrão o [template fixo todo em chinês](assets/提示词模板/完整视频提示词模板.txt), preenchem as nove seções conforme a [especificação do template](references/中文固定模板规范.md) e são entregues sem esperar o usuário pedir de novo. Título, corpo e termos de movimento de câmera, todos em chinês, sem tradução em inglês anexa; não se pode entregar apenas a tabela de direção, o template em branco ou a casca da página web. Quando só se pedem stills, não se força uma tarefa de vídeo.**

| Intenção | Entrega |
|---|---|
| Um still cinematográfico único | 1 shot independente |
| Tríptico, teste de cinema padrão | 3 shots independentes, depois empilhados verticalmente |
| Nove shots, nove imagens para contar história | 9 shots independentes, depois montados externamente em 3×3 |
| Prompts de vídeo por storyboard (分镜), plano de movimento de câmera | Corpo completo e copiável, dividido em segmentos conforme o enredo e o modo indicado pelo usuário; o cartão de direção serve para conferência interna e é anexado sob demanda; nenhuma mídia é gerada automaticamente |
| Imagens de storyboard com prompts de vídeo anexos | Imagens independentes, prompts completos correspondentes e papéis dos frames; a entrega de arquivos vem por padrão com TXT e HTML copiável; se o usuário quiser só um formato, atende-se ao pedido dele |
| Gerar vídeo de fato | Primeiro verificar as ferramentas de vídeo disponíveis e suas capacidades; executar apenas o escopo autorizado pelo usuário |

A quantidade segue o pedido do usuário. Sem número definido de stills, o padrão é o tríptico; não se expande por conta própria para nove shots só porque virará vídeo. Número de stills, de shots da edição e de segmentos gerados ficam separados: nove imagens não precisam corresponder a nove submissões; os três estados-chave de um mesmo plano longo também não são três cortes.

Por padrão, horizontal 2.39:1; 21:9 em proporção estrita é 7:3, e não 2.39:1. Quando o usuário especifica proporção exata, mantê-la e conferir os tamanhos de geração e de montagem; não esticar. O formato do vídeo se adapta à capacidade do backend escolhido; o recorte precisa preservar as áreas narrativas-chave.

Obedecer ao backend indicado pelo usuário. Quando o oficial embutido Image Gen é especificado, não se pode trocar silenciosamente para o 马良 (Maliao) ou outro serviço; a ferramenta de imagens não é um gerador de vídeo. Um backend desconhecido não impede escrever prompts de vídeo neutros, mas não se pode inventar parâmetros de API nem funcionalidades de controle supostamente suportadas.

## 2. Enredo e papéis das referências

Para histórias multi-shot, ler antes [story-state-continuity.md](references/story-state-continuity.md). Para nove shots, ler também [nine-shot-story-protocol-v3.md](references/nine-shot-story-protocol-v3.md).

- História completa ou shots já especificados: por padrão, storyboard (分镜) fiel, preservando eventos, ordem, relações e desfecho.
- Uma frase de premissa aberta: pode-se criar; distinguir fatos do usuário dos designs acrescentados.
- Tríptico expandido para nove shots: priorizar completar fases da ação, processo de aproximação, linhas de olhar e ambiente; não impor virada, sacrifício ou final aberto.
- Marcar a função de cada imagem de entrada: inspiração / estilo visual / personagem / cenário / produto / frame-âncora do enredo; pode acumular papéis, mas deixando claro o escopo preservado.
- A regra de “extrair apenas inspiração” não pode sobrepor ativos que o usuário pediu para restaurar. Frames-âncora de enredo já aprovados não podem ser reescritos pelo template de estilo.

Quando for preciso preservar o estilo visual das referências, manter frames de calibração já existentes ou corrigir desvio de estilo, ler [style-reference-fidelity.md](references/style-reference-fidelity.md). Distinguir “a referência não entra como um frame do vídeo final” de “a referência não pode ser inputada na geração”; não confundir um com o outro.

Para tarefas de ativos, novas posições de câmera ou continuidade espacial, ler [asset-space-protocol.md](references/asset-space-protocol.md). Declarar o espaço desconhecido como desconhecido; não disfarçar suposição de medição tridimensional.

## 3. Decisões de estética de cinema

Em cada shot, definir um evento principal, um ponto de observação e um ponto de aterrissagem da informação; micromoções, pausas e observação também são válidas, sem precisar fabricar conflito. Primeiro perguntar o que o espectador deve saber naquele momento; só então decidir posição de câmera, tamanho de plano e oclusões.

Quando o usuário limita explicitamente o tamanho de plano (ex.: “sem close-ups; priorizar as relações de cena e de ação”), registrar isso no ledger de shots (镜头账本); não inserir close-ups de olhos, mãos ou objetos que violem o limite em nome de refinamento ou de variedade.

- A composição nasce das relações: distância, intimidade, bloqueio, espera, poder ou observação — e não da fórmula “plano geral — subjetiva — close de olhos”.
- Fluxo do olhar: por onde entra, pelo que é guiado, sobre qual evidência-chave pousa. Nem todo shot precisa ser complexo.
- A cor vem de figurinos, arquitetura, clima e fontes de luz. Primeiro travar a paleta integrada e a lógica da fonte principal de luz; não forçar cada história a ter um número fixo de cores.
- Óptica e materiais: exposição crível, pele natural, suavização local, grão moderado. Evitar HDR sem motivação, pele plástica, néon, partículas e dispersão cromática global.
- Ao longo de todo o segmento, dosar o ritmo de tamanhos de plano e de densidade de informação, preservando os contracampos necessários, composições repetidas e shots de transição comuns. Não forçar shots adjacentes a mudar os quatro itens a cada vez.
- A posição das fontes de luz no mundo é contínua; trocar a posição de câmera pode mudar a direção da luz na tela, o que não equivale a mover a luz real.

## 4. Continuidade: identidade e estado separados

Montar uma biblia de continuidade (Continuity Bible) leve, repetindo apenas os fatos relevantes para o shot em questão:

    Mundo: era, hora, lugar, estruturas visíveis, lógica das fontes de luz, meio
    Identidade: ID do personagem, poucos pontos de ancoragem estáveis de aparência/figurino, relações
    Entidades: ID dos adereços-chave, quantidade, aparência; não tratar objetos transferíveis como âncoras permanentes de identidade
    Estado: por shot, portador, posição, aberto/fechado/danificado, fase da ação, visibilidade; histórias de metamorfose registram também imagem/ideia, forma parcial e entidade reconhecível
    Evidências: estado planejado e observação real da imagem, registrados separadamente

Depois que câmera, pulseira, guarda-chuva etc. são entregues, o portador original não pode carregar outra automaticamente por “continuidade de identidade”. Estar oculto/fora de quadro não é não existir; um reflexo não é uma entidade nova. Devolução, reparo e flashback permitidos pelo enredo exigem base de evento explícita.

Antes de gerar, montar o ledger de shots:

    Nº do shot | batida de origem | função | antes do shot→evento principal→depois do shot | posição de câmera e eixo | evidências visíveis | shots dos quais depende

O still representa apenas uma fase da ação; só o estado que passou pela aceitação real entra como referência para o fluxo seguinte. Não declarar que a ação foi gerada com sucesso com base apenas na descrição do prompt.

## 5. Espaço e entradas de referência

Os ativos de cena se dividem em “fatos visíveis / suposições com base / áreas desconhecidas”. Separar posição no mundo, eixo de ação dos personagens e esquerda-direita da tela.

Em cada shot, definir: zona onde a câmera pode estar, direção de filmagem, tamanho de plano, âncoras necessárias, oclusões, alcance das ações e o espaço desconhecido que seria exposto. Se a imagem única não oferece um verso crível, adotar primeiro uma posição de câmera conservadora; contracampo amplo ou órbita exige vista complementar, ou declaração explícita de extensão espacial aceita pelo usuário.

A proporção dos personagens é checada com pose, profundidade, contato com o solo e referências na mesma profundidade, sem fixar tamanho em pixels. Janela, porta e produto fixos não podem ser duplicados nem removidos por causa de troca de posição de câmera.

As entradas de referência são escolhidas por papel: referência de estilo visual, de identidade, de espaço, de estado atual. Poucas referências necessárias vencem inputar tudo sem seleção. A referência original pode sustentar estilo/identidade/espaço, mas não pode sobrescrever mudanças de estado já ocorridas depois; nem acumular erros citando apenas a imagem anterior.

## 6. Prompts de still

Cada shot é gerado de forma independente; é proibido pedir ao modelo que desenhe direto tríptico, grade de nove shots (九宫格) ou folha de storyboard. Depois de gerar, montar externamente, preservando as imagens-fonte substituíveis individualmente.

Ordem do prompt de imagem:

1. Quadro único, meio e formato explícito.
2. Identidade, espaço e estado atuais relevantes para este shot.
3. Fase da ação deste shot e evidências-chave.
4. Posição física da câmera, direção de filmagem, tamanho de plano, intenção de perspectiva.
5. Informações decisivas de primeiro plano/plano médio/fundo.
6. Fontes de luz, paleta integrada, características limitadas de imagem.
7. Exclusões enxutas compatíveis com o backend.

A base live-action é usada conforme a necessidade, sem empilhar tudo:

> 独立真人电影静帧，真实场地，自然皮肤纹理，高光柔和过渡，克制的场景设计，细微且不均匀的胶片颗粒。(Still cinematográfico live-action independente, locação real, textura de pele natural, transição suave de altas luzes, cenografia contida, grão fílmico fino e desigual.)

Não transportar intactos para o imagem-para-vídeo os termos negativos de still, as descrições longas de personagem ou as “etiquetas de distância focal”. O texto da focal expressa intenção; não prova que o backend executou com precisão os parâmetros ópticos.

## 7. Ação de vídeo e movimento de câmera

Ler primeiro o [protocolo de organização de vídeo](references/video-motion-protocol.md) e, pelo roteamento dele, [direção e continuidade](references/director-workflow.md) e [método de escrita de prompts](references/prompt-writing.md). Ao usar o Seedance 2.5, ler também a [adaptação de entrada](references/seedance-25-profile.md). Quando o usuário especifica outro modelo, adaptar àquele backend, sem forçar a troca pelo Seedance.

Escolher ativamente pelo enredo entre shot único contínuo, edição multi-shot, shots independentes ou extensão de vídeo existente; com informação suficiente, decidir diretamente a segmentação razoável, sem tratar “dividir em dois ou três” como pergunta obrigatória. Quando é preciso manter a capacidade de retrabalho shot a shot, pode-se entregar shot a shot; um mesmo evento pode ser agrupado por batidas, mas marcando um a um os números de shot cobertos, os pontos de corte e os estados contínuos, sem dividir em três partes iguais mecanicamente.

O corpo de cada segmento é independente e completo, usando as nove seções da [especificação do template chinês fixo](references/中文固定模板规范.md): 片段任务 (Tarefa do segmento)、素材绑定 (Vinculação de materiais)、场景与起始状态 (Cenário e estado inicial)、分镜时间轴 (Linha do tempo do storyboard)、摄影机与焦点 (Câmera e foco)、表演与物理反馈 (Atuação e feedback físico)、光线与画风 (Luz e estilo visual)、声音与台词 (Som e diálogos)、结束状态与限制 (Estado final e restrições). Ler antes a especificação e o template de lacunas, e depois preencher todo o conteúdo real; não deixar as instruções de lacuna, nem substituir o corpo por “demais itens idem”, por números de imagens não vinculadas ou por uma checklist interna. Um shot único curto pode ter uma frase por seção; o comprimento em caracteres não é qualidade. Quando o usuário especifica explicitamente outro formato, respeita-se o formato dele, sem apagar informações silenciosamente.

Deslocamento de câmera, panning, zoom e mudança de foco são expressos separadamente; movimentos compostos têm ordem e base espacial explícitas. Os papéis de referência de primeiro frame, estado intermediário, estado final e identidade não podem ser misturados. O conteúdo real das imagens e do vídeo original tem prioridade sobre prompts antigos; após mudar a ordem dos materiais, atualizar todas as vinculações em sincronia.

Definir pontos de segundo e trajetórias é intenção, não interface obrigatória frame a frame. Escrever apenas prompts não compra nem gera vídeo; não se apresenta a checagem textual como movimento validado. Para continuidades complexas, usar [check_plan.py](scripts/check_plan.py) para checar o registro de estados declarado; o script não entende imagens nem julga qualidade artística.

## 8. Orquestração, retrabalho e registro

A fila pode ser organizada por grupos de três shots, mas aceitar primeiro os shots de mudança de estado-chave e só depois gerar os que dependem deles. Não usar mecanicamente a primeira imagem de estado inicial para guiar todos os shots seguintes.

A cada vez, registrar número do shot, revisão, prompt exato, referências inputadas e seus papéis, caminho de retorno, estados planejado e observado. Se a ferramenta fornece versão do modelo/seed, registrar também; não inventar. A ordem não pode ser inferida apenas pelo horário de modificação.

Ao falhar, localizar a causa: instruções contraditórias / backend não cumpriu / estado de referência desatualizado / capacidade insuficiente. Corrigir apenas o shot correspondente e reverificar as dependências a jusante. Por padrão, no máximo duas reexecuções direcionadas automáticas por shot; se ainda falhar, reportar os itens não aprovados e o que precisa ser complementado, sem retries infinitos. Se o usuário definir outro orçamento, obedecer.

Diante de bloqueio de segurança, primeiro verificar se o pedido é permitido; não contornar restrições omitindo fatos centrais. Só quando o pedido original em si é permitido e a expressão alternativa continua fiel é que se tenta reescrita conforme; se for preciso mudar o enredo central, explicar e perguntar.

Antes de montar os nove shots, ler as [instruções multiplataforma](references/九镜拼版使用说明.md). Em macOS / Linux, preferir o [script de montagem em Python](scripts/compose_nine_shot_storyboard.py) (Python 3.9+ e Pillow); a [entrada PowerShell](scripts/compose-nine-shot-storyboard.ps1) original, fora do Windows, passa automaticamente ao Python, e no Windows mantém o backend original. Conferir antes dependências, parâmetros e proporção alvo; não chamar System.Drawing em macOS / Linux.

Manter 9 shots independentes, 3 trípticos verticais e 1 folha de contato; por padrão, pequeno intervalo preto, sem texto adicional, sem esticamento. Saída no diretório definido pelo usuário; sem definição, usar um diretório exclusivo da tarefa. Faltando dependência, reportar claramente, ou usar ambiente virtual dentro de tarefas que permitam instalar dependências; não regenerar imagens-fonte que já deram certo para contornar erro de montagem. O HTML e os scripts de checagem de prompts continuam usando apenas a biblioteca padrão do Python, sem exigir Pillow.

## 9. Aceitação: primeiro os fatos, depois a estética

Gates duros: fatos-chave do enredo original, identidade e personagens de aparição obrigatória, quantidade/posse dos adereços, estilo visual/meio especificados, topologia espacial, alcance das ações, compatibilidade do primeiro frame de entrada, integridade dos arquivos. Quando o usuário pede personagem reconhecível, só sombra ou silhueta de fumaça não conta como concluído; identidade materializada e fonte são aceitas separadamente.

O resultado é registrado como “aprovado / reprovado / impossível julgar”, com evidências visíveis; o que não dá para ver não conta como aprovado. Falha em gate duro não pode ser compensada por pontuação estética total, nem declarada “resolvida”. Ao entregar rascunho, marcar explicitamente os itens não aprovados.

- Entre shots, checar tanto a emenda vizinha quanto a causalidade à distância; por exemplo, depois que o shot 5 deixa a pulseira, o pulso no shot 9 ainda deve estar vazio.
- A checagem de fidelidade usa o mapeamento “fatos da história original → evidências nos shots”; quando necessário, recontar a história sem olhar as anotações. Não chamar de teste cego uma autochecagem feita já vendo as respostas.
- No vídeo, checar início, meio, fim e os momentos-chave da ação, distinguindo movimento do sujeito e movimento da câmera; stills não provam fatos temporais como “meio tempo atrasado”.
- Depois que os fatos passam, avaliar composição, cor, ritmo, materiais e meio; não impor a mesma quota de número de shots a temas diferentes.
- Quando só se checam prompts/regras, não reportar taxa de sucesso de imagens ou vídeos.

## 10. Recursos e entrega sob demanda

- Quando o usuário pede um palco de ensaio de storyboards (分镜预演台) editável, gestão de materiais em pastas, grupos de geração de mesma cor ou orquestração mista de storyboard/ativos, ler a [especificação de handoff do palco de ensaio](references/分镜预演台交接规范.md) e reutilizar o [código-fonte interativo completo](assets/storyboard-rehearsal) e o [script de build](scripts/build_rehearsal_html.py). É uma ferramenta Beta independente; não substituir pela página estática de prompts antiga, nem tratar projeto de demonstração ou cache do navegador como conteúdo aprovado pelo usuário.

- Preservar estilo visual das referências, frames de calibração e correção de estilo: [style-reference-fidelity.md](references/style-reference-fidelity.md).
- Arquivos, prompts e entrega empacotada: [delivery-contract.md](references/delivery-contract.md), ler ao preparar os arquivos de entrega.
- Enredo multi-shot, mudanças de adereços: [story-state-continuity.md](references/story-state-continuity.md).
- Organização dos nove shots: [nine-shot-story-protocol-v3.md](references/nine-shot-story-protocol-v3.md); o nome de arquivo antigo é mantido para compatibilidade com referências existentes.
- Ativos, troca de ângulo, proporções, eixo espacial: [asset-space-protocol.md](references/asset-space-protocol.md).
- Prompts de vídeo/vídeo: [video-motion-protocol.md](references/video-motion-protocol.md).
- Como escrever o corpo completo: [prompt-writing.md](references/prompt-writing.md); ler [video-prompt-examples.md](references/video-prompt-examples.md) apenas quando for preciso um complemento curto de shot único.
- Corpo chinês fixo e entrega padrão: [especificação do template chinês fixo](references/中文固定模板规范.md)、[template de lacunas](assets/提示词模板/完整视频提示词模板.txt); antes de gravar os arquivos, rodar a [checagem de estrutura do corpo](scripts/check_prompt_template.py).
- Papéis das referências de vídeo e cartão de direção: [director-workflow.md](references/director-workflow.md).
- Entrada do Seedance 2.5 e limites de parâmetros: [seedance-25-profile.md](references/seedance-25-profile.md).
- Fontes dos métodos da comunidade: [research-notes.md](references/research-notes.md), ler somente quando for preciso citar fontes de pesquisa.
- Checagem e retrabalho de vídeo: [testing.md](references/testing.md), sem tratar casos não executados como taxa de sucesso.
- Quando a textura da imagem precisa de ajuste: [cinema-dna-v4-anti-ai.md](references/cinema-dna-v4-anti-ai.md); v4 é o nome de um patch histórico de estilo, não a versão atual do skill.
- Para ampliar óptica, temas ou métodos de pôster, ler [cinema-dna-full-spec.md](references/cinema-dna-full-spec.md) por seção, sem carregar o documento inteiro por padrão.

Só imagens: entregar as imagens e as notas de verificação necessárias. Só prompts: organizar e entregar o corpo completo pelos segmentos já escolhidos, sem chamar backends de mídia automaticamente. Imagens com prompts: deixar claros número do shot, caminho da imagem, papel do frame, prompt correspondente e itens não verificados. Não ler por padrão a galeria de exemplos nem acrescentar pôster.

A entrega de arquivos usa por padrão prompts completos em TXT diretamente copiáveis, com o idioma dos diretórios seguindo o usuário; projetos em chinês usam diretórios em chinês. O pacote de imagens com prompts oferece por padrão um workbench HTML em que storyboard, papéis das referências e corpo se correspondem, usando a [especificação de entrega](references/delivery-contract.md) e o [build_prompt_html.py](scripts/build_prompt_html.py). Se o usuário quiser apenas texto no chat ou TXT, não se acrescenta página web; não se substitui por arquivo MD o formato que ele pediu explicitamente.

O workbench reutiliza o [template de HTML](assets/prompt-workspace/template.html) que acompanha o pacote e o logo original do FANTASY, sem reescrever às pressas outra página para a mesma função. Exemplo em [workbench que abre direto](examples/分镜与提示词.html); método de chamada e de revisão nas [instruções de uso em chinês](工作台使用说明.txt). Preservar as posições relativas entre scripts e assets; o gerador embute o logo, mas imagens, TXT e vídeo ainda precisam ser compartilhados junto com o diretório da tarefa. Quando o usuário especifica explicitamente outra marca ou outro layout, atender ao pedido dele.
