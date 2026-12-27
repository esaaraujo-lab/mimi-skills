---
name: imagem-flux
description: Geração e edição de imagens com a API BFL FLUX (FLUX.2 pro/max/klein, FLUX.1 Kontext) para a MAISON de MiMi — endpoints, polling assíncrono, preços, edição a partir da foto real do produto. Use quando o dono pedir geração por IA com FLUX, sempre a partir da foto real do produto.
---

# Imagem FLUX (BFL API) — MAISON de MiMi

> **Prompt negativo APOSENTADO para FLUX/Wan (o dono, 15/12/2026):** FLUX não aceita prompt negativo — proibição vira descrição positiva (ver `prompts-mimi` §3.10). Não montar bloco negativo para esta rota.

> **Adaptação MiMi das regras da casa (valem por cima de tudo):** `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4).
> - **Regra nº 0 (IMAGEM MODELO):** a FLUX edita a foto real do produto; nunca cria do zero. Sem foto-modelo, parar e avisar. **Nunca gerar imagem aleatória.**
> - **Nunca escrever texto na imagem gerada** — texto é composto depois, no builder (`imagem-python`).
> - Sem marca de designer; sem preço quando esgotado (ver `catalogo-perfumes` antes de qualquer preço).
> - CTA "comenta X que eu te mando" **PROIBIDO** pela regra 6, sem exceção.
> - Metadados MiMi (Regra nº 3) em toda imagem entregue; **nunca metadado de IA**.
> - Regra anti-repetição: conferir `postados` antes de criar — gancho, texto ou visual já usado não volta.
> - Cores: fundo azul forte escuro #1A2E5A + 60-30-10 (`sistema-cores-60-30-10`); voz da Fabiana em 1ª pessoa em qualquer copy.
> - **Chave só via env/cofre, nunca no repo:** `BFL_API_KEY` vem de variável de ambiente ou do cofre; nunca em arquivo, chat, memória ou commit. Pedir a chave ao dono pela entrada segura. Sem chave válida, a rota está travada — não prometer geração.
>
> **Fonte e licença:** adaptado de `bfl-api` (Black Forest Labs, `bfl-skills/skills/bfl-api/SKILL.md`) — MIT License, Copyright (c) 2026 Black Forest Labs Inc. Preços e endpoints conforme a fonte; confirmar em https://bfl.ai/pricing antes de cotar ao dono.

## 1. Antes de gerar — verificar a chave

```bash
echo $BFL_API_KEY
```

Vazio ou erro "Not authenticated" → parar e pedir a chave ao dono pela entrada segura. **Nunca** colar a chave no chat nem salvá-la em arquivo.

## 2. Endpoints base

| Região | Endpoint | Uso |
|---|---|---|
| Global | `https://api.bfl.ai` | Padrão, com failover automático |
| UE | `https://api.eu.bfl.ai` | Conformidade GDPR |
| EUA | `https://api.us.bfl.ai` | Residência de dados nos EUA |

Autenticação: header `x-key: $BFL_API_KEY`.

## 3. Modelos e preços (1 crédito = US$ 0,01)

### FLUX.2 (preço por megapixel — cresce com a resolução)

| Modelo | Path | 1º MP | +MP | Melhor para |
|---|---|---|---|---|
| FLUX.2 [klein] 4B | `/v1/flux-2-klein-4b` | 1,4c | 0,1c | Volume alto, tempo real |
| FLUX.2 [klein] 9B | `/v1/flux-2-klein-9b` | 1,5c | 0,2c | Qualidade/velocidade |
| FLUX.2 [pro] | `/v1/flux-2-pro` | 3c | 1,5c | Produção — **padrão da MiMi** |
| FLUX.2 [max] | `/v1/flux-2-max` | 7c | 3c | Qualidade máxima |
| FLUX.2 [flex] | `/v1/flux-2-flex` | 5c | 5c | Tipografia, controles ajustáveis |
| FLUX.2 [dev] | — | grátis | grátis | Dev local (não comercial) |

Fórmula: `(primeiroMP + (MPsaída − 1) × preçoMP) + (MPentrada × preçoMP)` em centavos.

### FLUX.1

| Modelo | Path | Preço/imagem | Melhor para |
|---|---|---|---|
| FLUX.1 Kontext [pro] | `/v1/flux-kontext` | US$ 0,04 | Edição com contexto (a partir da foto real) |
| FLUX.1 Kontext [max] | `/v1/flux-kontext-max` | US$ 0,08 | Edição, qualidade máxima |
| FLUX1.1 [pro] | `/v1/flux-pro-1.1` | US$ 0,04 | Texto→imagem padrão |
| FLUX1.1 [pro] Ultra | `/v1/flux-pro-1.1-ultra` | US$ 0,06 | Altíssima resolução |
| FLUX1.1 [pro] Raw | `/v1/flux-pro-1.1-raw` | US$ 0,06 | Ar fotográfico espontâneo |
| FLUX.1 Fill [pro] | `/v1/flux-pro-1.0-fill` | US$ 0,05 | Inpainting |

**Para a MiMi, o uso é edição a partir da foto real (I2I):** FLUX.2 aceita `input_image` direto (sem endpoint de edição separado); Kontext é o especialista em edição. Todos os FLUX.2 suportam até 8 imagens de referência (`input_image`, `input_image_2` … `input_image_8`); klein, até 4. No prompt, referenciar por número: "o frasco da imagem 1 no cenário da imagem 2".

## 4. Fluxo básico (assíncrono)

1. **POST** no endpoint do modelo → resposta `{ "id", "polling_url" }`.
2. **GET** no `polling_url` até `status: Ready` (ou `Error`).
3. **Baixar imediatamente** — a URL do resultado **expira em 10 minutos**. Nunca guardar a URL; guardar o arquivo baixado.

```bash
# 1. Enviar (edição a partir da foto real)
curl -s -X POST "https://api.bfl.ai/v1/flux-2-pro" \
 -H "x-key: $BFL_API_KEY" \
 -H "Content-Type: application/json" \
 -d '{"prompt": "O frasco da imagem 1 sobre pedra bege, fundo bege claro, luz suave de estúdio, sem texto", "input_image": "https://exemplo.com/foto-real.jpg", "width": 1024, "height": 1024}'

# 2. Consultar
curl -s "POLLING_URL" -H "x-key: $BFL_API_KEY"

# 3. Baixar (assim que Ready)
curl -s -o saida.png "URL_DO_RESULTADO"
```

Limite de concorrência: 24 requisições simultâneas (tier padrão). Começar com polling; webhook só para produção em volume.

## 5. Como usar na MiMi — o fluxo

1. **Confirmar a chave e o custo antes de prometer** (§1 e §3) e o "sim" do dono ao custo.
2. **Foto-modelo obrigatória** (Regra nº 0): a FLUX edita a foto real, nunca cria do zero.
3. **Prompt:** escrever em `prompts-mimi` (prompt-base + dados do catálogo + gancho do momento). Para edição por referência: descrever só o que muda, não re-descrever o que já está travado na foto. **Sem texto na imagem** — o prompt nunca pede letras, palavras ou rótulo novo.
4. **Gerar, conferir o rótulo:** frasco, rótulo, cor e forma intactos — qualquer distorção descarta a peça e só ela é regenerada.
5. **QC:** `qc_check.py` até 0 falhas + metadados MiMi (`--fix`). **Nunca metadado de IA.**
6. **Custo:** informar o custo real por imagem ao dono; nunca pagar API sem ordem expressa dele.

## 6. O que NÃO fazer

- Gerar sem foto-modelo ou sem chave válida; prometer geração com a rota travada.
- Inventar frasco/rótulo; pedir texto, preço ou marca de designer na imagem.
- Salvar a chave em `.env` versionado, arquivo, chat ou memória — `.env` sempre no `.gitignore`.
- Guardar URLs de resultado (expiram em 10 min) em vez do arquivo baixado.
- Pagar qualquer API sem ordem expressa do dono.

Ver também: `imagem-python` (rota padrão), `imagem-ia` (outras rotas de IA e status das chaves), `foto-produto`, `prompts-mimi`, `qc`, `master-criacao-imagem`.

## Enriquecimento operacional (13/12/2026)

**Procedimento (rota paga — trava antes do gasto):**
1. Confirmar as 3 travas antes de prometer qualquer coisa: ordem do dono, chave válida no cofre/env (sem exibir valor) e custo estimado aprovado. Rota travada se declara travada.
2. Foto-modelo real como `input_image`; prompt em `prompts-mimi` (bloco fixo + dialeto FLUX §3.10 — FLUX não tem prompt negativo: proibição vira descrição positiva), descrevendo só o que muda — cenário/luz/notas sutis — e nunca texto, preço ou rótulo novo.
3. Modelo pela tarefa: edição a partir da foto real (FLUX.2 [pro] padrão da casa; Kontext especialista em edição); resolução do formato final, sem pagar megapixel à toa.
4. POST → polling até `Ready` → baixar o arquivo na hora (URL expira em 10 min); guardar arquivo, nunca a URL.
5. Conferir frasco/rótulo/cor/forma contra a foto-modelo; distorceu → descarta só ela. Metadados MiMi e `qc_check.py` 0 falhas antes de entregar, com custo real informado.

**Exemplo da casa:** o padrão de erro que esta rota precisa evitar é o do Horde no Invictus BC116 e na boa-noite — rótulo distorcido 3x cada. Na FLUX, a mesma peça só passa se o rótulo da foto real sair intacto e legível no zoom; "parecido" reprova, como o modelo 3D do J'adore rejeitado 4x.

**Erros registrados a evitar:** gerar sem foto-modelo ou sem chave e prometer prazo; pedir tipografia na imagem (texto é do builder); salvar chave em arquivo/chat/commit ou ecoar valor em log; guardar URL de resultado em vez do arquivo; pagar API sem ordem expressa; re-gerar o lote inteiro por uma imagem errada.

**Critério de aceite/QC:** frasco idêntico ao da foto-modelo, sem texto gerado, metadados MiMi (nunca de IA), `qc_check.py` 0 falhas e custo registrado. Sem chave/custo aprovado, o entregável é o prompt pronto + a trava nomeada, não uma promessa.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
