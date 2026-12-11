---
name: imagem-ia
description: Rotas de IA para gerar/editar imagens da MAISON de MiMi — MegaGen, Qwen/SiliconFlow, Z.ai, Horde — com o status real de cada chave. Use quando o Python não basta e o Elton pedir geração por IA (ex.: frames do filme, frame a frame).
---

# Criação de imagem por IA — MAISON de MiMi

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4) + `prompts-mimi` (escrever o prompt). **Rota padrão é Python (`imagem-python`)** — IA só por pedido do Elton, e só a partir da foto real do produto. Exceção registrada: para os frames do filme, o Elton ordenou IAs frame a frame (03/12/2026 14:30) — ver §4.

## 1. As rotas e o status real (05/12/2026)

| Rota | O que faz | Status real | Quando usar |
|---|---|---|---|
| **MegaGen** (`~/workspace/user/files/mega_gen_hub__5__0_dlf4.py`, venv `megagen-venv/`) | CLI de geração imagem/vídeo/texto/áudio, 8 providers | Sem chave SiliconFlow, cai no Horde. **Nenhuma imagem de teste gerada** (Regra nº 0) | Ponto de entrada único das rotas de IA |
| **Qwen-Image-Edit** (via MegaGen: Pollinations → SiliconFlow → Horde) | Edição a partir da foto real — preserva rótulo e texto; **a rota de edição mais promissora** | **Travada sem chave:** Pollinations precisa de chave Pollen (não existe); SiliconFlow precisa de chave `sk` (não existe; conta .cn bloqueada por verificação de identidade chinesa; conta internacional com Google em criação, conclusão não confirmada); hoje cai no Horde | Edição de imagem a partir da foto real — pedir ao Elton: chave SiliconFlow `sk` ou Pollen, pela entrada segura, nunca no chat |
| **Horde** (anônimo, SD 1.5) | Geração/edição sem chave | Funciona, mas **distorce rótulos** (Invictus BC 116 reprovado 3x) e tem fila (~15 min). **Nunca para foto da Fabiana** — só produto | Último recurso, só produto, com QC rigoroso do rótulo |
| **Z.ai CogView** (conector `custom.z-ai`, helper `zai_api.py`) | Imagem (CogView) e vídeo (CogVideoX) | **BLOQUEADO por saldo insuficiente** (HTTP 429, erro 1113, testado 02/12 e 03/12). Texto GLM funciona (flash grátis) | Retestar só depois que o Elton recarregar a conta |
| **SiliconFlow** (direto) | Qwen-Image-Edit-2509 | Sem chave `sk` — ver Qwen acima | — |
| **OpenRouter** | Pago, vários modelos | Pago — **só com opt-in explícito do Elton** | — |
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
- Usar Horde para foto de pessoa; usar Dreamina com marca d'água sem cortar (decisão do Elton 02/12) — ver `ferramentas-ia`.
- Pedir senha/chave no chat — chaves só pela entrada segura; nunca em arquivo, chat ou memória.
- Pagar qualquer API sem ordem expressa do Elton.

## 4. O filme (exceção)

Para os frames do filme Chance, o Elton ordenou IAs frame a frame (03/12/2026). Na prática: a IA gera os keyframes (capa/notas/detalhe/causa) e o Python/ffmpeg monta — gerar 565 frames literalmente é inviável. Sem chave, a rota fica travada (ver §1) e o filme segue na versão Python v4 (`teste-chance-animacao-v4-python.mp4`, aguardando veredito do Elton). Ver `stop-motion`.

Ver também: `imagem-python` (rota padrão), `prompts-mimi`, `ferramentas-ia` (mapa de ferramentas), `master-criacao-imagem` (sub-master do ramo).
