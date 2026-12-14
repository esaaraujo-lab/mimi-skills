---
name: edicao-video
description: Montagem de vídeos da MAISON de MiMi — vários clipes viram reel, e material de venda vira montagem com espinha de vendas (gancho → dor → demonstração → prova → CTA). Método adaptado do OpenChatCut, sem o app: a edição é feita com as rotas MiMi (ffmpeg/Python). Use quando o Elton pedir para montar um vídeo a partir de vários clipes, ou transformar material de produto em vídeo que vende.
---

# Edição de Vídeo — MAISON de MiMi

> **Adaptação MiMi das regras da casa (valem por cima de tudo):** `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4) + `legendas-instagram` (texto legível) + `reels-transicoes` (montagem) + `reels-narrados` (narração) + `reels-cortes-legendas` (cortes de vídeo longo) + `stop-motion` (filme).
> - **Regra nº 0:** a edição nasce de vídeo/foto real da MiMi (Fabiana, produto, rotina); nunca gerar cena do zero. Sem material-fonte, parar e avisar.
> - **Nunca escrever texto na imagem gerada** — texto em vídeo só como legenda queimada no padrão `legendas-instagram` (Poppins Bold 46 px a 720x1280, bloco amarelo #FFF3C6 ou contorno, máx. 2 linhas, meio do quadro só do produto).
> - Sem marca de designer; sem preço quando esgotado (ver `catalogo-perfumes`); nunca inventar preço, oferta, garantia ou afirmação que o material não comprova — o texto da oferta vem do catálogo ou do Elton; se não houver, perguntar.
> - CTA "comenta X que eu te mando" **PROIBIDO** pela regra 6, sem exceção.
> - Metadados MiMi (Regra nº 3) no arquivo entregue; regra anti-repetição: conferir `postados` — trecho, gancho ou frase já postada não volta.
> - Cores: fundo azul forte escuro #1A2E5A + 60-30-10; voz da Fabiana em 1ª pessoa.
> - Vídeo MiMi é dinâmico e suave: **nada de balanço, tremor ou vai-e-vem lateral** (Regra nº 4); cortes em pontos naturais de fala, nunca no meio da palavra. **Exceção nomeada (Elton 13/12/2026): Girl Zoom In** — zoom suave e contínuo nos detalhes/notas do perfume permitido nesse formato; o resto da Regra nº 4 segue.
> - Nada é postado sem aprovação do Elton — a montagem é rascunho até ele aprovar.
>
> **Fonte e licença:** método adaptado de OpenChatCut (`skills/openchatcut/SKILL.md`, `src/agent/skills/multi-clips-to-reels`, `ecommerce-product-montage`, `export`) — licença do projeto (ver `pacote-skills-mimi/externas/quarentena/OpenChatCut/LICENSE`). **Só o método (roteiro de montagem) foi adaptado; nenhum código, script, setup ou aplicativo foi copiado, instalado ou executado.** O OpenChatCut é um editor com servidor MCP local (`localhost:5199`) — **não instalado e não usado**: a MiMi edita com ffmpeg/Python (`reels-transicoes`, `reels-cortes-legendas`, `stop-motion`). As ferramentas MCP citadas na fonte (`submit_export`, `load_skill`, `begin_edit_session` etc.) **não existem aqui** — a exportação segue o §4 desta skill.

## 1. O que cobre

- **Montagem multi-clipes → reel:** vários clipes/fotos viram um reel, highlight ou recap.
- **Montagem de produto que vende:** material de produto/UGC/b-roll vira vídeo curto com espinha de vendas.
- **Exportação:** presets por plataforma (Instagram Reels primeiro).

## 2. Montagem multi-clipes → reel

1. **Inventário antes de cortar:** para cada clipe — duração, formato, assunto, movimento/energia, qualidade do áudio, duplicatas, momentos fortes, ativos de papel fixo (logo, QR, foto do produto, áudio).
2. **Confirmar que vários clipes carregam o vídeo.** Se um vídeo longo define a história e o resto é só apoio, usar `reels-cortes-legendas`.
3. **Perguntar só o que falta e muda a edição:** plataforma, quantidade, duração, público, estilo, legendas/texto, música, opções ou criação direta. Se faltar mais de uma coisa, perguntar tudo de uma vez.
4. **Dar um papel a cada clipe:** gancho, contexto, prova, demonstração, emoção, transição, desfecho, end card, logo/QR, evidência do produto, trilha. **Nem todo clipe merece tempo de tela** — o que não tem papel, fica de fora.
5. **Plano compacto antes de cortar:** para cada saída — clipes/faixas escolhidos, gancho de abertura, ordem dos planos e papel de cada um, ritmo, duração, tratamento da plataforma, riscos.
6. **Se o Elton pediu criação direta e deu as constraints, seguir após apresentar o plano.** Se o material variar muito ou a quantidade for alta, montar primeiro o reel mais forte e só depois os demais.
7. **Arco voltado ao espectador:** gancho → contexto → escalada/prova → desfecho. Num reel só de destaques, o desfecho pode ser o momento mais forte ou um recap.
8. **Empacotar para a plataforma:** formato/crop, título, legendas, música/sincronia de batida, motion graphics leves, transições, rampas de velocidade ou zooms — só quando melhorarem ritmo ou clareza.
9. **QA antes de dizer que está pronto:** plano mais forte primeiro, propósito da sequência claro, saídas distintas, nenhuma afirmação sem base, formato da plataforma, quantidade/duração pedidas, nomes das timelines, pronto para exportar.

### Regras da montagem

- Começar com o visual mais forte ou a promessa mais clara. Não apresentar cada ativo devagar.
- Cortar com agressividade suficiente para manter o ritmo, sem perder o contexto.
- Não amostrar todos os ativos por igual. Não repetir planos parecidos, salvo se a repetição criar ritmo ou comparação.
- Não construir montagem sem contexto quando o Elton precisa de um reel claro.
- Não usar legenda/título para inventar afirmação sem base. Não deixar efeito de embalagem esconder seleção fraca.
- Para vários reels pedidos, criar ângulos distintos — não quase-duplicatas da mesma filmagem.

## 3. Montagem de produto que vende (espinha de vendas)

O erro a evitar: montagem bonita sem espinha de vendas — imagem forte, cortes agradáveis e zero motivo para o espectador agir.

1. **Fixar o único trabalho da edição:** qual objeção ela dissolve ou qual ação ela empurra (salvar, tocar, comprar, seguir). Se o briefing não disser, propor e confirmar com o Elton.
2. **Inventariar o material por papel de venda,** não por arquivo: demonstração hero, reação UGC, prova (avaliação/resultado), b-roll de contexto, card de preço/oferta. O que não preenche papel, fica estacionado — não é forçado.
3. **Montar a espinha antes de cortar:** gancho (0–3 s, abre o loop) → dor/contexto → demonstração → prova → CTA. Cada batida mapeia para uma posição da espinha; clipe sem posição é cortado.
4. **Abrir com o gancho de um momento real,** não com card de título. Os 3 primeiros segundos abrem um loop ("você está fazendo X errado") ou mostram o resultado; logo no início perde o scroll.
5. **Colocar a demonstração onde o espectador está curioso,** não onde o roteiro diz "demo". A demonstração prova o gancho; se o gancho é um resultado, a demo mostra o caminho até ele.
6. **Inserir a prova como interrupção de padrão,** não como bloco. Uma linha real de avaliação ou um quadro de resultado vale mais que uma montagem de provas empilhadas.
7. **Segurar o CTA o tempo de ler.** Preço, oferta e a ação exata ganham cada um uma batida legível; CTA piscado por um corte é CTA que ninguém executa.
8. **QA pela espinha, não pela lista de cortes:** um espectador frio consegue dizer a oferta e a ação depois de assistir uma vez? Se não, a edição não vende nada.
9. **Reportar a cobertura da espinha** e qualquer papel sem material usável, para a seção fraca ser sinalizada antes de entregar.

### Regras da montagem de venda

- **Espinha acima de polimento.** Um corte simples na posição certa vale mais que um corte bonito que quebra o argumento.
- **Gancho é momento, não card.** Abrir com imagem que cria tensão ou mostra o resultado; cards de título vêm depois, se vierem.
- **Um trabalho por edição.** Uma edição tentando resolver todas as objeções não resolve nenhuma.
- **Prova interrompe, não empilha.** Um ponto de prova crível vale mais que cinco fracos.
- **CTA legível.** Preço, oferta e ação com batida própria; nunca piscar o CTA.
- **Afirmações ancoradas.** Sem preço, garantia ou promessa inventada. Perguntar quando o material não diz.

## 4. Exportação (rotas MiMi — ffmpeg, não o app)

- **Instagram Reels:** H.264 High 4.2, 4,5 Mbps (maxrate 5000k), AAC 128k, 1080x1920, 3–90 s.
- **YouTube Shorts:** H.264 High 4.2, 12 Mbps, AAC 192k (só se pedido). **TikTok:** H.264, CRF 18, preset slow, AAC 128k (só se pedido).
- **Legendas:** arquivo `.srt` (e `.txt` quando pedido) com o timing real das palavras; a legenda queimada segue `legendas-instagram` (ffmpeg + `.ass`, Poppins Bold 46 px).
- **Validação pós-exportação:** arquivo reproduzível, 1080x1920, áudio presente e não silencioso, tamanho dentro do limite da plataforma, codec H.264, duração dentro do pedido. Falha → re-renderizar antes de entregar.
- **Nunca sobrescrever um arquivo existente** — usar nome numerado (`nome (1).mp4`). Entregar o vídeo final no chat, não só o primeiro se houver vários.

## 5. Formato do plano (apresentar ao Elton antes de cortar)

- O único trabalho desta edição
- Inventário do material por papel, com o que falta
- Mapa da espinha: tempo → posição → clipe → por que merece aquele lugar
- Tipo de gancho (loop aberto / resultado) e o momento usado
- Prova e a interrupção que ela cria
- Batidas do CTA: preço, oferta, ação, cada uma com duração
- Riscos: afirmação sem base, demo fraca, CTA curto, gancho que não pousa

Ver também: `reels-cortes-legendas` (vídeo longo → cortes), `reels-transicoes` (montagem cinematográfica), `reels-narrados` (narração), `legendas-instagram` (texto legível), `stop-motion` (filme), `qc`, `postados`, `master-criacao-imagem`.

## Enriquecimento operacional (13/12/2026)

### Da pasta de clipes ao reel (ordem executável)
1. Inventário por papel, não por arquivo: gancho, contexto, demonstração, prova, emoção, transição, desfecho, end card. Clipe sem papel fica fora — nem todo material merece tela.
2. Espinha antes do corte: gancho 0–3s (momento real ou resultado, nunca card de logo) → dor/contexto → demonstração onde a curiosidade está → prova como interrupção (1 linha real vale mais que pilha) → CTA com batida legível própria (preço só em estoque, oferta e ação separados).
3. Movimento MiMi: dinâmico e suave, 0,75x padrão; sem balanço, tremor ou vai-e-vem lateral (Regra nº 4). Girl Zoom In é a exceção nomeada: zoom contínuo numa direção nos detalhes/notas. Cortes em ponto natural de fala, nunca no meio da palavra.
4. Texto só como legenda queimada `legendas-instagram` (Poppins Bold 46px a 720x1280, contorno/bloco, máx. 2 linhas, meio do quadro do produto); nunca texto dentro de imagem gerada, nunca sobre o frasco.
5. Exportar e validar: 1080x1920 (ou 720x1280 da rota reels-mimi), H.264, áudio presente e não silencioso, duração pedida, metadados MiMi, nome numerado sem sobrescrever. Assistir 1x como espectador frio: dá para dizer oferta e ação? Se não, a espinha falhou, não o polimento.

### Exemplos da casa
- Morning Routine Qaed corrigido (30,9s): progressão 0%→100% é a espinha; usar só a versão corrigida (slides 3 e 7 refeitos).
- Virada Coco Natal (24,3s, sem estoque, sem preço): % marcam transformação do cenário, frasco fixo; sazonal novo troca perfume e data, nunca repete Coco/Natal.
- Comando pronto: `comandos-muse-mimi` 27/44/73/110 (roteiro 30s, reel de perfume, frasco real).

### Erros a evitar
- Montagem bonita sem espinha; vários reels quase-duplicados da mesma filmagem (ângulos distintos ou um só).
- Imagem estática passada por vídeo; legenda inventando afirmação que o material não comprova; urgência/preço inventados.
- Sobrescrever arquivo existente; entregar só o primeiro de vários vídeos pedidos.

### Aceite
Plano apresentado antes de cortar (trabalho único, mapa tempo→papel→clipe, riscos), export validado, aprovação do Elton/semana aprovada, POSTADOS registrado.

## Voz e cortes locais — Kokoro + Whisper (13/12/2026)

Testado na VM a partir do pipeline @leopavan.ia (reel DgqYXBctuyZ): `~/workspace/tools/voz-cortes/` + venv `~/workspace/tools/voz-cortes-venv`.
- **Kokoro TTS** (int8, 116MB total): vozes pt-BR pf_dora (fem), pm_alex/pm_santa (masc). Uso MiMi: rascunho de narração e timing antes da voz clonada da Fabiana; provisório Aria/Helio. Não substitui a voz da casa em peça final sem ordem do Elton.
- **faster-whisper tiny** (int8): transcrição pt com timestamps pra corte automático e legenda .ass. Passar áudio como array numpy (soundfile) — caminho de arquivo quebra no PyAV atual (`metadata_errors`).
- Um de cada vez: RAM livre típica 1,1–1,6GB; não rodar junto de render Blender/Remotion.

## Geradores de vídeo IA locais — FreeVideo/Open Generative AI (auditados 13/12/2026)

- **FreeVideo** (`FlashML-org/FreeVideo`, MiniMax H3 local): exige RTX 30+ 8 GB VRAM + 16 GB RAM — **não roda na VM** (sem GPU, 7,8 GiB RAM). Se o Elton gerar num PC/Mac com GPU dele, o mp4 entra aqui como clipe comum: conferir balanço/tremor (Regra nº 4), aplicar 0,75x padrão, Girl Zoom In só como zoom contínuo numa direção, legenda queimada fora do frasco, metadados MiMi e QC antes de postar. Pesos H3 têm licença com restrições — conferir uso comercial antes de peça de venda.
- **Open Generative AI** (`Anil-matcha/Open-Generative-AI`): vídeo é nuvem paga via Muapi (não é grátis; local exige GPU). Sem ordem + orçamento do Elton, não usar; as rotas de vídeo da casa seguem no `gerar.py` (skill `imagem-ia` §5).
- Detalhe e números: `~/workspace/tools/gerador-gratis/testes/inventario/open-generative-ai-freevideo.md`; tabela na skill `ferramentas-ia`.

## HyperFrames + yt-dlp (reel DguiD4wBC13, testado 13/12/2026)

- **yt-dlp** ✅ incorporado: `~/workspace/tools/yt-dlp <url>` (wrapper com
  `--js-runtimes node`; venv sem certifi por causa da CA do proxy).
  Baixar referência pública pra análise/corte de estudo
  (`--download-sections "*0-5"` pra trecho). Instagram sem login não
  baixa — reel IG pela rota instagram-cli da casa. Material de terceiro
  é referência, nunca peça (Regra nº 0).
- **HyperFrames** (heygen-com/hyperframes, Apache-2.0): vídeo = HTML +
  GSAP → MP4 determinístico, alternativa ao Remotion sem React.
  CLI 0.10.42 testada (`init` portrait 1080×1920 ok em
  `tools/hyperframes/teste-mimi`, sempre `--skip-skills` e `TMPDIR` no
  workspace), mas **render bloqueado nesta VM**: exige Chrome Headless
  Shell (~512MB) em cache de pais privados e o home é group-writable;
  /tmp tem 512MB. Destrave nomeado: `HYPERFRAMES_BROWSER_PATH` com
  Chrome instalado. Enquanto isso, rota de vídeo programático da casa
  segue Remotion/ffmpeg. Detalhe e licenças: skill `ferramentas-ia`.
