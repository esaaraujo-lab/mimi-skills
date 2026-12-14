---
name: ferramentas-ia
description: Ferramentas de IA gratuitas para a operação da MAISON de MiMi — o que cada uma faz, qual rota usar e o que NÃO copiar
---

# Ferramentas de IA gratuitas — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (Elton, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc`. As regras de lá valem por cima de qualquer ferramenta externa. Nenhuma ferramenta desta skill publica sozinha — todo rascunho espera a aprovação do Elton.

## 1. O que é

O mapa das ferramentas de IA gratuitas que a operação da MiMi usa (ou avaliou): o que cada uma faz, qual rota usar, qual o status real de cada uma e o que NÃO copiar de posts sobre elas.

## 2. Quando usar

- Antes de escolher uma ferramenta para gerar/editar imagem, vídeo, texto ou voz.
- Antes de pagar ou prometer um recurso — conferir o status aqui e na página oficial.

## 0. Fonte

Post do @poderartificial (Poder Artificial, 249.911 seguidores, verificado), "Tem IA boa além das que todo mundo já usa", carrossel de 6 slides, 28/11/2026 — https://www.instagram.com/p/DgT-rBrjrwT/ — 7.115 curtidas, 80 comentários. Arquivos brutos: `~/workspace/ig-post-DgT-rBrjrwT.json` e `~/workspace/ig-post-DgT-rBrjrwT-understanding.json`.

Transcrição slide a slide (quadrinho na Muralha da China: um jovem pergunta e o robô "PODER ARTIFICIAL" responde):
- Slide 1: "Como resumo um PDF de 300 páginas?" — "Usa o Kimi."
- Slide 2: "Como transformo uma foto em vídeo?" — "Usa o Dreamina" (animando um pássaro a partir da foto).
- Slide 3: "Qual IA grátis uso no dia a dia?" — "Usa o DeepSeek."
- Slide 4: "Como clono minha voz com IA?" — "Usa o MiniMax Audio."
- Slide 5: "Como crio imagens profissionais de graça?" — "Usa o Qwen."
- Slide 6 (fecho): "Onde aprendo mais sobre IA?" — "É só seguir o PODER ARTIFICIAL!" (botão SEGUIR).

Legenda: Kimi lê e resume PDFs longos; DeepSeek é o chat do dia a dia, com limite diário de uso; Qwen cria imagens direto no chat; Dreamina transforma foto em vídeo e o grátis sai com marca d'água; MiniMax Audio clona a voz e o uso comercial é só a partir do plano Starter. Aviso da legenda: não colar dados sensíveis, como em qualquer IA.

## 3. Como usar — as ferramentas: o que fazem, onde entram na MiMi e o status real

| Ferramenta | O que faz | Plano grátis | Uso na MiMi | Rota / estado (atualizado 03/12/2026) |
|---|---|---|---|---|
| Kimi (Moonshot AI) | Chat de contexto longo; lê e resume PDFs longos | Grátis (limites de uso) | Ler PDFs longos de pesquisa (tendências, catálogos de fornecedor) | Opção secundária — ver § "O que o post acrescenta" |
| Kimi K3.1 Pro | Chat de contexto longo (1M), modelo novo | Grátis via NVIDIA (build.nvidia.com) | Texto longo / pesquisa — rota do MegaGen | **Adicionado ao MegaGen 02/12/2026** — rota `text --provider nvidia --model kimi-k3.1-pro` (integrate.api.nvidia.com); **falta a chave nvapi- gratuita** (sem cartão, pela entrada segura) — testado com chave falsa (403 = rota certa). Status: a confirmar quando a chave real chegar |
| DeepSeek | Chat de texto do dia a dia | Grátis, com limite diário | Escrever prompts, legendas, roteiros | **Texto apenas — não gera imagem** |
| Qwen (Qwen-Image / Qwen-Image-Edit) | Cria e edita imagens no chat; o Edit preserva rótulo e texto | Grátis no chat e via Pollinations (`qwen/qwen-image`) | Edição de imagem a partir da foto real do produto — a rota de edição mais promissora | MegaGen: fallback Pollinations → SiliconFlow → Horde; hoje cai no Horde. **SiliconFlow .cn BLOQUEADO** — exige verificação de identidade chinesa; **conta internacional com Google em criação** (conclusão não confirmada — a confirmar) |
| Wan (vídeo) | Gera vídeo | Via Pollinations | Rota de vídeo do MegaGen | Precisa de chave Pollen — status a confirmar |
| Dreamina (ByteDance / Jimeng) | Foto → vídeo (Seedance) e imagem (Seedream) | ~120 créditos/dia; exporta COM marca d'água visível, 720p, uso pessoal | Animar a foto do produto para reels/GTA | Grátis com a marca d'água cortada (decisão do Elton 02/12); ver § "O que NÃO fazer" |
| MiniMax Audio | Clona voz a partir de ~10 s de áudio; TTS em 40+ idiomas | 3 vozes, ~10 mil créditos/mês, uso pessoal com crédito | Narração de reels narrados | Conta pessoal (decisão do Elton 02/12); Fabiana já autorizou clonar a voz — ver § "O que NÃO fazer" |
| Z.ai (conector custom.z-ai) | Chat GLM (texto) + CogView (imagem) + CogVideoX (vídeo) | Flash grátis (glm-4.7-flash) para texto | Texto (GLM) funciona; imagem/vídeo são rota alternativa conectada | **Imagem/vídeo BLOQUEADOS até recarregar: testados 02/12/2026 e falharam por saldo insuficiente (HTTP 429, erro 1113).** Texto (chat) verificado 02/12 — modelos GLM 4.5 a 5.4 listados. Ver `~/workspace/custom-connectors/custom.z-ai/CONNECTOR.md` |

## O que o post acrescenta (e o que já estava avaliado)

Avaliação anterior (02/12/2026, post do @isaque.ia, "Seis IAs chinesas, todas de graça"): Qwen e DeepSeek já estavam avaliados — Qwen-Image-Edit como melhor rota de edição, DeepSeek só texto. Novidades deste post: Kimi, Dreamina e MiniMax Audio.

- **Qwen:** confirma a avaliação anterior. Usar via API (SiliconFlow/Pollinations), não pesos locais — os pesos abertos do Qwen restringem uso comercial sem licença separada.
- **Wan (vídeo)** não aparece neste post; continua sendo a rota de vídeo do MegaGen via Pollinations (precisa de chave Pollen — a confirmar).
- **Z.ai** (conector custom.z-ai, já conectado): CogView (imagem) e CogVideoX (vídeo) testados 02/12/2026 — **sem saldo (HTTP 429, erro 1113), BLOQUEADO até recarregar**. Não assumir que funciona; verificar o saldo antes de usar. Texto (GLM) funciona.
- **Kimi K3.1 Pro** (02/12/2026): rota nova no MegaGen via NVIDIA gratuita — falta só a chave nvapi- (pela entrada segura). Kimi comum continua sendo nuvem: só material público, nunca dados sensíveis.

## 5. O que NÃO fazer — divergências: o que NÃO copiar

- **Dreamina grátis tem marca d'água → reprova no QC** (BRAND-CONTEXT §4: nunca logo ou marca d'água na imagem gerada; vale para vídeo também). **Decisão do Elton (02/12/2026): cortar a marca d'água** — o vídeo do plano grátis passa a ser usável depois de cortada a marca, e mesmo assim passa pelo QC (frasco intacto, metadados da MiMi). Verificação: o grátis sai com marca d'água foi confirmado em 3 fontes (filmora.wondershare.com, nemovideo.com, saastrials.com — checado 29/11/2026).
- **MiniMax — conta pessoal, voz da Fabiana autorizada (decisão do Elton, 02/12/2026).** Usar a conta pessoal para o MiniMax; **a Fabiana já autorizou clonar a voz dela** para os reels narrados. Nunca clonar a voz de outra pessoa. O áudio clonado é fundido com o vídeo narrador e o vídeo final leva os metadados da MiMi (decisão do Elton, 02/12/2026). Ressalva: o plano grátis é uso pessoal segundo os termos do MiniMax — a licença comercial é a do Starter (US$ 5/mês); se a conta pessoal estiver no grátis, conferir o plano antes de usar o áudio num post da loja. A voz da Muse é a Aria (escolha do Elton) — não é para ser clonada aqui. Verificação: termos confirmados no FAQ da minimax.io e em 3 comparadores (out/2026).
- **Kimi é nuvem:** o conteúdo colado sai do sandbox. Regra de Ouro (02/12/2026): PDF e material de leitura passam primeiro pelo conversor local `~/workspace/tools/pdf-to-md/convert.py` (sem tokens, OCR local). Kimi só para material público, nunca dados sensíveis — o próprio post avisa.
- **Limites e preços mudam com frequência** (créditos/dia variam por fonte e região) — conferir na página oficial antes de pagar ou prometer; nunca citar os números do post como fixos.
- **O CTA do post ("segue o @poderartificial") não é CTA da MiMi.** CTAs da MiMi: compartilhar/salvar/marcar amiga/WhatsApp (regra 6 proíbe "comenta X").
- **O formato do post (quadrinho na Muralha da China, robô) é o estilo do autor** — não é formato da MiMi.
- **Nunca prometer uma ferramenta como funcionando sem conferir o status acima** — Z.ai imagem/vídeo sem saldo, SiliconFlow .cn bloqueado, Kimi K3.1 Pro sem chave: o que não conseguir confirmar, marcar "a confirmar".

## 4. Regras do QC que se aplicam (resumo — texto integral em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc`)

- **Regra nº 0 (IMAGEM MODELO):** toda edição de imagem (Qwen, Dreamina) parte SEMPRE da foto real do produto; sem foto modelo, parar e avisar.
- **Regra nº 2:** nunca colar a foto num fundo — a imagem tem que nascer integrada.
- **Regra nº 3:** toda imagem gerada leva os metadados da MiMi (Make Xiaomi, Model 2207117BPG, Artist Maison de MiMi, Copyright © Maison de MiMi, Software Maison de MiMi, ImageDescription "Maison de MiMi — a maior referência em perfumes árabes e importados | fabiana.eu.org", DateTime, sem GPS) — nunca metadados de IA. Vídeo: mesma exigência quando o formato permitir.
- **Regra nº 4 (MOVIMENTO EM VÍDEO):** filme DINÂMICO, sem balanço/tremor, 0.75x — nada de zoom, pan, slide-in, rotação, jitter, passo marcado ou balanço; o v6/v7 estático foi só teste, não é o filme atual. Ver `~/workspace/qc/REGRAS.md`.
- **Regra 6:** nunca nome de grife designer em post de Brand Collection; nunca pedir "comenta X".
- **Regra 11:** perfume sem estoque vai sem preço em lugar nenhum.
- **Regra 12:** toda postagem termina com os 4 links da loja, nesta ordem (Instagram, loja, Marketplace, Facebook).
- Texto integral das regras em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc`.

## Enriquecimento operacional (13/12/2026)

**Procedimento de escolha de rota:**
1. Nomear a tarefa (texto, edição de imagem, foto→vídeo, voz, leitura de PDF) e só então abrir a tabela — ferramenta não se escolhe por hype de post.
2. Conferir o status real registrado e, se a decisão envolve pagar/prometer, a página oficial no dia: limite, marca d'água, licença comercial e saldo mudam sem aviso.
3. Rota viva e gratuita primeiro; rota bloqueada (sem saldo, sem chave, verificação pendente) se declara bloqueada com o destrave nomeado — nunca se promete como funcionando.
4. Material sensível não vai para nuvem de terceiro: PDF/leitura passa antes pelo conversor local (Regra de Ouro); chave só pela entrada segura/cofre.
5. Saída de qualquer ferramenta passa pelo mesmo funil da casa: foto real (Regra nº 0), anti-colagem, metadados MiMi, QC e aprovação do Elton.

**Exemplo da casa:** Z.ai imagem/vídeo testados 02/12 e bloqueados por saldo insuficiente — texto GLM funciona, imagem/vídeo não se promete até recarregar. Dreamina grátis sai com marca d'água (reprova no QC; decisão registrada de cortar e ainda assim passar pelo QC) e MiniMax só com a voz da Fabiana autorizada, conferindo o plano antes de uso comercial.

**Erros registrados a evitar:** copiar número de crédito/preço de post como fixo; colar dado sensível em chat de nuvem; clonar voz de outra pessoa; usar pesos/ferramenta com restrição comercial como se fosse livre; adotar o CTA/formato do post-fonte como se fosse da MiMi; instalar MCP/ferramenta com chave embutida de terceiro.

**Critério de aceite/QC:** rota escolhida com status conferido e datado, custo/limite conhecidos antes do uso, e peça final aprovada no QC da casa. Status não confirmado = "a confirmar", escrito assim.

## Auditoria @startwithankitt "8 AI video tools" (13/12/2026)

Post https://www.instagram.com/p/Dgzx9uREqyj/ auditado ferramenta a
ferramenta com teste via código (relatórios em
`~/workspace/tools/gerador-gratis/testes/inventario/startwithankitt-*.md`).
**Nenhuma incorporável ao gerar.py** — alegações do carrossel não se
confirmam nos sites oficiais:

| Ferramenta | Alegação | Realidade |
|---|---|---|
| PAVO AI | ilimitado grátis | pago; starter credits, watermark, API só Studio |
| VEER AI (Vheer) | 300/dia | login web; free 50 créditos/mês, uso pessoal |
| TAFVIDEO (TAAFT) | 100/dia | login web; cota verdadeira, comercial após login, sem API |
| DIGEN AI | 80/mês | login web; 50 créditos/dia, watermark, pode publicar imagem free |
| VIDU AI | 50/mês | API paga (401 sem chave); web free c/ watermark, sem comercial |
| GOOGLE FLOW | 30/mês | login Google; real 50 créditos/dia; API Veo paga |
| DOLA AI | 15/mês | termos vedam uso comercial e automação — descartada |
| GOOGLE VIDS | 7/mês "completamente grátis" | login Google; 60s/mês de clipes IA, sem API |

Uso possível: manual logado no navegador (Flow, Vids, TAAFT) se o Elton
quiser, fora do script. CTA "comenta FREE" do post é proibido na MiMi.

## Pipeline "canal dark grátis" @leopavan.ia — auditado e testado (13/12/2026)

Fonte: reel instagram.com/reel/DgqYXBctuyZ (07/12/2026). Veredito: conseguimos quase tudo aqui, sem OpenClaw (já temos o Muse; agente externo não se instala sem auditoria) e sem canal dark (nosso uso é MiMi, com rosto e voz da casa).

| Peça | Conseguimos? | Evidência |
|---|---|---|
| FFmpeg edição/junção | Já temos | ffmpeg 8.1.2 na VM, base de reels-mimi/stop-motion |
| Kokoro TTS local | Sim, testado 13/12 | `tools/voz-cortes/` (modelo int8 89MB + vozes 27MB, venv `tools/voz-cortes-venv`); vozes pt-BR pf_dora/pm_alex/pm_santa; frase de 3,9s gerada em ~23s com carga do modelo. Voz genérica — narração da MiMi segue voz clonada da Fabiana; Kokoro serve rascunho/rascunho de timing e voz Aria/Helio provisória |
| Whisper transcrição/cortes | Sim, testado 13/12 | faster-whisper tiny int8 (~75MB cache HF), transcreveu o áudio Kokoro exato em ~10s, com timestamps. Bug: PyAV novo quebra `decode_audio` — passar array numpy (soundfile) em vez de caminho |
| Pexels/Pixabay/Unsplash | Parcial | skill `busca-imagens-banco`; Openverse sem chave já testado; Pexels/Pixabay/Unsplash pedem chave grátis do Elton (guia entregue 11/12, nenhuma chave ainda) |
| Pinterest API | Não incorporar | API oficial é de anúncios/pins próprios, não banco livre; scraping fere termos e direito de imagem — Regra 0 e licença mandam banco com licença clara |
| Apify US$5/mês | Não incorporar | scraping pago-por-uso, mesma objeção de licença; conta/chave nova sem ganho sobre banco licenciado |
| OpenClaw + LLM grátis | Não | agente externo redundante com o Muse; LLM grátis via chave de terceiros (GitHub/Groq/Ollama/Cloudflare) só com decisão do Elton e chave no cofre |

RAM da VM é o limite: ~1,1–1,6GB livres em uso típico — Kokoro int8 e Whisper tiny rodam um de cada vez, não em paralelo com render pesado.
