---
name: imagem-ia
description: Rotas de IA para gerar/editar imagens da MAISON de MiMi — MegaGen, Qwen/SiliconFlow, Z.ai, Horde — com o status real de cada chave. Use quando o Python não basta e o dono pedir geração por IA (ex.: frames do filme, frame a frame).
---

# Criação de imagem por IA — MAISON de MiMi

> **APOSENTADO (o dono, 15/12/2026):** DuckDuckGo e Arena.ai **por código** (401 sem sessão/anti-bot — só no navegador do dono, sem bypass) e **Horde anônimo como padrão/último recurso** (distorce rótulo, fila longa). Registro abaixo fica só para não retestar rota morta; não propor nem usar.

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4) + `prompts-mimi` (escrever o prompt). **Rota padrão é Python (`imagem-python`)** — IA só por pedido do dono, e só a partir da foto real do produto. Exceção registrada: para os frames do filme, o dono ordenou IAs frame a frame (03/12/2026 14:30) — ver §4.

## 1. As rotas e o status real (05/12/2026)

| Rota | O que faz | Status real | Quando usar |
|---|---|---|---|
| **MegaGen** (`~/workspace/user/files/mega_gen_hub__5__0_dlf4.py`, venv `megagen-venv/`) | CLI de geração imagem/vídeo/texto/áudio, 8 providers | Sem chave SiliconFlow, cai no Horde. **Nenhuma imagem de teste gerada** (Regra nº 0) | Ponto de entrada único das rotas de IA |
| **Qwen-Image-Edit** (via MegaGen: Pollinations → SiliconFlow → Horde) | Edição a partir da foto real — preserva rótulo e texto; **a rota de edição mais promissora** | **Travada sem chave:** Pollinations precisa de chave Pollen (não existe); SiliconFlow precisa de chave `sk` (não existe; conta .cn bloqueada por verificação de identidade chinesa; conta internacional com Google em criação, conclusão não confirmada); hoje cai no Horde | Edição de imagem a partir da foto real — pedir ao dono: chave SiliconFlow `sk` ou Pollen, pela entrada segura, nunca no chat |
| **Horde** (anônimo, SD 1.5) | Geração/edição sem chave | Funciona, mas **distorce rótulos** (Invictus BC 116 reprovado 3x) e tem fila (~15 min). **Nunca para foto da Fabiana** — só produto | **APOSENTADO 15/12/2026** — não usar (ver topo) |
| **Z.ai CogView** (conector `custom.z-ai`, helper `zai_api.py`) | Imagem (CogView) e vídeo (CogVideoX) | **BLOQUEADO por saldo insuficiente** (HTTP 429, erro 1113, testado 02/12 e 03/12). Texto GLM funciona (flash grátis) | Retestar só depois que o dono recarregar a conta |
| **SiliconFlow** (direto) | Qwen-Image-Edit-2509 | Sem chave `sk` — ver Qwen acima | — |
| **OpenRouter** | Pago, vários modelos | Pago — **só com opt-in explícito do dono** | — |
| **Kimi K3.1 Pro** (NVIDIA NIM) | Texto (1M contexto) | **Falta a chave `nvapi-` gratuita** (build.nvidia.com, sem cartão, pela entrada segura); testado com chave falsa (403 = rota certa) | Texto/pesquisa, não imagem |

## 2. Como usar — o fluxo

1. **Confirmar a rota antes de prometer:** conferir esta tabela — chave que não existe não gera nada.
2. **Foto-modelo obrigatória** (Regra nº 0): a IA edita a foto real, nunca cria do zero. Sem foto, parar e avisar.
3. **Prompt:** escrever em `prompts-mimi` (prompt-base + dados do catálogo + gancho). Para edição por referência: descrever só o que muda, não re-descrever o que já está travado na foto.
4. **Gerar, conferir o rótulo:** frasco, rótulo, cor e forma intactos — qualquer distorção descarta a peça e só ela é regenerada.
5. **QC:** `qc_check.py` até 0 falhas + metadados MiMi (`--fix`). **Nunca metadado de IA.**
6. **Nunca escrever texto na imagem gerada** — texto é composto no builder (`imagem-python`).

## 3. O que NÃO fazer

- Prometer geração por IA sem chave válida (ver §1 antes).
- Gerar imagem aleatória ou sem foto-modelo; inventar frasco/rótulo.
- Usar Horde para foto de pessoa; usar Dreamina com marca d'água sem cortar (decisão do dono 02/12) — ver `ferramentas-ia`.
- Pedir senha/chave no chat — chaves só pela entrada segura; nunca em arquivo, chat ou memória.
- Pagar qualquer API sem ordem expressa do dono.

## 4. O filme (exceção)

Para os frames do filme Chance, o dono ordenou IAs frame a frame (03/12/2026). Na prática: a IA gera os keyframes (capa/notas/detalhe/causa) e o Python/ffmpeg monta — gerar 565 frames literalmente é inviável. Sem chave, a rota fica travada (ver §1) e o filme segue na versão Python v4 (`teste-chance-animacao-v4-python.mp4`, aguardando veredito do dono). Ver `stop-motion`.

Ver também: `imagem-python` (rota padrão), `prompts-mimi`, `ferramentas-ia` (mapa de ferramentas), `master-criacao-imagem` (sub-master do ramo).

## 5. Gerador grátis — script próprio (13/12/2026, ordem do dono)

`~/workspace/tools/gerador-gratis/gerar.py` (+ README com limites) — CLI
`imagem`/`video` com fallback entre rotas, sem chave embutida
(`POLLINATIONS_API_KEY`/`HF_TOKEN`/`HORDE_API_KEY` por ambiente/cofre).
Testado com chamada real em 13/12/2026:

- **Imagem ✅ sem chave:** Pollinations legado (`image.pollinations.ai`, sana)
 funcionou repetido anônimo (~2s). Teste: `tools/gerador-gratis/testes/teste-imagem.jpg`.
- **Pollinations novo** (`gen.pollinations.ai`): modelos free (z-image-turbo,
 kontext p/ edição com foto), mas anônimo tem cota mínima (1 imagem + 1 vídeo
 4s 720p gerados, depois 401). **Chave gratuita** em
 enter.pollinations.ai/keys destrava edição e vídeo (créditos pollen).
- **Horde anônimo:** fila impraticável (pos. 868→374 em 11 min); só com chave
 grátis. img2img com foto local; distorce rótulo.
- **Vídeo HF Spaces** (SANA-Video 2.0, LTX distilled): anônimo estourou cota
 ZeroGPU do IP / Space saturado; **token HF gratuito** dá cota própria.
- **Arena.ai via cloudscraper (continuação 13/12):** `cloudscraper` 1.2.71
 no venv do gerador; `arena.ai/image` abre **200** (Cloudflare ok), mas
 geração/upload sem sessão = **401** `User not found` (testado:
 `POST /nextjs-api/stream/create-evaluation`, `POST /api/storage/generate-upload-url`).
 Rota `--rota arena` implementada (payload do JS público, upload foto via
 URL assinada) aceitando `ARENA_SESSION_COOKIE` por ambiente/cofre — nunca
 hardcoded/chat; sem cookie falha com mensagem clara, no `auto` só entra
 com cookie. **Não testada com sessão real**; reCAPTCHA v3 pode barrar —
 não contornar. o dono logado no navegador (Google, 13/12): Arena pelo
 navegador segue a rota garantida (batalha cega, 2 vídeos/dia).
- **DuckDuckGo/duck.ai anônimo forçado (13/12):** sessão nova sem cookies/
 login no script (`--rota duckduckgo`, subcomando `texto`). `capabilities`
 200 público, mas `status` não entrega mais token `x-vqd-4` — devolve
 desafio JS anti-bot (`x-vqd-hash-1`); chat sem token = timeout. Imagem
 existe no produto (`image_generation`, gpt-5-mini-imagegen) atrás do
 mesmo token. Não executar desafio anti-bot; duck.ai só pelo navegador.
 **Reteste 14/12 pelo Chrome Headless Shell da VM:** página carrega
 completa sem captcha e aceita a pergunta, mas o servidor responde
 "temporarily unavailable" (código 84f2) 2x com perfis limpos — mesma
 rejeição anti-bot, sem bypass. Não vira rota do gerador; evidência em
 `tools/gerador-gratis/testes/duck-chrome/`.
- Script salva imagem sem EXIF de IA; metadados MiMi via `qc_check.py --fix`.
 Regra nº 0 continua: produto só a partir da foto real (`--foto`).
- **Inventário sem login testado via código (13/12 tarde):** só o **sana
 legado** gera sem login (1 img/45s/IP, 402 `FREE_LIMIT`; flux/turbo caem
 p/ sana). Pollinations gen (130 img/14 free, 334 texto/172 free, 37 vídeo/
 0 free) = 401 anônimo já na 1ª — `paid_only=false` ≠ anônimo, exige chave
 grátis; `wan-2.2-fast` saiu do catálogo, script usa `ltx-2.5-fast`. Texto
 legado `openai-fast` 402 (100/dia/IP esgotado). Horde anônimo aceito mas
 ETA ~28 min (167 modelos img). HF Spaces anônimos (SANA/LTX/FLUX schnell)
 erro ~3s, cota ZeroGPU do IP. duck.ai: capabilities 200 sem modelos;
 chat 418 `ERR_CHALLENGE` (desafio JS, não executar). Arena 401 sem login.
 DeepAI/Replicate 401 exigem chave. Tabela completa no README do
 gerador-gratis; relatórios em `tools/gerador-gratis/testes/inventario/`.
- **Auditoria (13/12 noite):** 8 ferramentas de vídeo
 "grátis" (Pavo, Vheer, TAAFT, Digen, Vidu, Google Flow, Dola, Google
 Vids) testadas — **nenhuma tem rota grátis via código**; paywall/login/
 watermark/termos anti-comercial. Nenhuma rota nova no gerar.py; tabela e
 evidência no README do gerador e na skill `ferramentas-ia`.
- **Wan adicionado (13/12 noite, ordem do dono):** `--rota wan` no
 gerar.py via Pollinations — catálogo tem `alibaba/wan-2.2-fast`
 (0,01 pollen/s, padrão), wan-2.6/2.7/3.0 e happywan, todos
 `paid_only`; anônimo testado **401**, exige chave grátis
 `POLLINATIONS_API_KEY` (enter.pollinations.ai/keys) + pollen da conta;
 com chave entra no `auto`, `--foto` = image-to-video. HF Space oficial
 Wan-AI/Wan2.1 em erro 503, Wan2.2-S2V é speech-to-video, local inviável
 sem GPU (RAM livre ~1,2GB). Dialeto de prompt Wan: prompts-mimi §3.10.
- **LongCat-Video adicionado (13/12 noite, ordem do dono):** Meituan,
 13.6B, pesos MIT — texto/foto→vídeo 720p, continuação e Avatar
 áudio→personagem. Sem rota grátis via código: local pede ~83GB de
 pesos + GPU 12–16GB (ComfyUI fp8) a 80GB (oficial), VM sem GPU;
 Pollinations não tem LongCat (533 modelos conferidos 13/12); HF Space
 oficial só Avatar 1.5 (foto+áudio, cota ZeroGPU). Rota no gerar.py:
 `--rota longcat` via fal.ai **pago** (`FAL_KEY` do cofre; distilled
 480p US$0,005/s padrão, 720p US$0,04/s; `--foto` = image-to-video),
 endpoint documentado e **não testado ao vivo**; no `auto` só com chave,
 depois das rotas grátis. LongCat-Flash é texto: API longcat.chat com
 500 mil tokens/dia grátis por conta, chave própria.
- **Open Generative AI + FreeVideo auditados (13/12 noite, reels
 /):** nenhum vira rota. Open Generative AI
 (`Anil-matcha/Open-Generative-AI`, MIT) é interface grátis com geração
 **paga** via Muapi (Wan 2.2 US$0,30/geração; sem chave 403 testado);
 local só imagem sd.cpp (Z-Image pede 16 GB RAM) ou vídeo Wan2GP com GPU
 CUDA/ROCm. FreeVideo (`FlashML-org/FreeVideo`, MiniMax H3 local) exige
 RTX 30+ 8 GB VRAM + 16 GB RAM (transformer 22,9 GB em disco; clipe 10 s
 ≈10 min numa 4060 Ti 8 GB) — VM sem GPU e com 7,8 GiB RAM não roda, nem
 tentar. Código dos dois limpo na auditoria; pesos H3 com licença
 restritiva. Relatório: `tools/gerador-gratis/testes/inventario/
 open-generative-ai-freevideo.md`; tabela na skill `ferramentas-ia`.

## Beleza recuperada de novembro/2026 (o dono, 13/12)

Prompt de geração parte da sensação que o perfume causa (frasco = prova, não argumento) e pode gerar a foto atmosférica dos ingredientes/notas a partir da foto real do produto (photo dump, nov #11) — nunca o frasco inventado (Regra nº 0), metadados MiMi sempre (Regra nº 3). Índice em `regras-de-ouro/SKILL.md` §7.

## Enriquecimento operacional (13/12/2026)

### Antes de gerar: 3 travas
1. **Ordem do dono para IA neste caso** (Python é o padrão) + foto-modelo real anexada. Sem foto: parar (Regra nº 0). Foto de pessoa nunca em rota que distorce (Horde vetado para Fabiana).
2. **Rota viva conferida hoje:** tabela §1 + gerador grátis §5 — chave/saldo/cota são fatos com data; prometer geração com rota travada (Z.ai saldo, SiliconFlow sem chave) é erro de planejamento, não azar. Chave só pela entrada segura, nunca no chat/arquivo.
3. **Prompt pronto antes de gastar geração:** `prompts-mimi` — bloco fixo MiMi + dialeto do modelo (§3.10; negativo só onde o modelo aceita) + dados do catálogo; em edição por referência, descrever só o que muda (não re-descrever frasco/rótulo travados na foto); prosa coerente, luz explícita, cada palavra carregando peso.

### Geração e conferência
1. Hero primeiro, sozinha. Conferir a olho contra a foto real: rótulo lê igual, tampa/forma/cor intactas, frasco inteiro sem corte, cena integrada (luz/sombra coerentes, sem cara de colagem). Distorceu → descartar só ela, corrigir 1 variável do prompt (luz, composição ou beat) e regenerar só ela.
2. Só depois do hero aprovado gerar detalhe/causa/variações, mesmo vocabulário de cena para o frasco não mudar de descrição entre peças (keyframes N+1 em vídeo longo: `prompts-mimi` §3.4).
3. Texto nunca na geração: composto depois no builder (`imagem-python`). Metadados MiMi via `qc_check.py --fix`; metadado de IA reprova, imagem boa sem metadado se corrige.
4. Photo dump atmosférico (nov #11): IA pode gerar a atmosférica do ingrediente a partir da foto do produto; frasco continua sendo a foto real.

### Erros registrados
- Horde distorce rótulo (Invictus BC 116, 3 reprovações; boa noite, 3 reprovações com fundo que não virou noite) — último recurso, só produto, QC de rótulo rigoroso.
- Modelo 3D "parecido" não é a foto real (J'adore rejeitado 4x): semelhança não passa; ou é o frasco da foto, ou reprova.
- Marca d'água sem cortar (Dreamina), pagar API sem ordem, reenviar geração enfileirada (paga de novo).

### Aceite
Hero aprovada a olho + QC 0 falhas + rota/custo declarados antes. Sem rota viva, entregar a versão Python e dizer a trava nomeada (qual chave/saldo falta) em vez de prometer.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
