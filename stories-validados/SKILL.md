---
name: stories-validados
description: Catálogo das stories já validadas da MAISON de MiMi — 66 imagens prontas em 9:16 (J'adore, Chants Tenderina e todas as que já passaram no QC), com origem, uso e regra de reutilização sem repetir.
---

# Stories Validados — MAISON de MiMi

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Catálogo de dados: `catalogo-perfumes`. Ganchos: `ganchos-virais`. Índice completo (tabela): `~/workspace/qc/stories/INDICE-STORIES-VALIDADOS.md`.

## 1. O que é

O banco único de **stories já validadas**: tudo o que passou no QC e/ou já foi
postado como story no @maison.demimi, pronto para reutilizar **sem repetir**
— com a imagem do perfume no padrão J'adore (V62/V63), a Chants Tenderina
(V64/V65) e todas as demais que já passaram no QC.

- **Pasta das prontas:** `~/workspace/qc/stories/validados/` — **66 arquivos**,
 todos **720x1280 (9:16)**, metadados MiMi (Regra nº 3),
 `qc_check.py --tipo story`: **66/66 APROVADO, 0 falhas** (05/12/2026).
- **Build reproduzível:** `validados/build_validados.py` (cópia / downscale /
 crop central / extensão do fundo da própria foto — nunca colagem, Regra nº 2).
- **Contagem:** postadas 27 · agendadas 06/12: 15 · agendado sem confirmação
 no ar 2 (V08 Flower, V35 Polo Blue) · prontas sem data 17 ·
 QC aprovado aguardando o dono 5 (conselhos).

## 2. Regra de reutilização (anti-repetição, o dono 05/12/2026)

1. **Antes de reutilizar qualquer story: conferir `~/workspace/qc/POSTADOS.md` / `.json`.** Story com status `postado` **não volta** igual — só volta com texto, gancho, cor ou CTA novos (e aí é peça nova, não reutilização).
2. Story `agendado` (06/12) **não pode ser usada antes do slot** — ela já tem data.
3. Story `pronto sem data` pode ir ao ar no próximo slot livre do mesmo tipo (bom dia, tweet, boa noite), com aprovação do dono no marcador do dia.
4. **Nunca reutilizar:** 5-verdades antigas (substituídas), enquete (piloto não aprovado), La Nuit boa noite (cancelada), reprovadas — ver §6.
5. Ao reutilizar, **registrar em POSTADOS** a nova data/uso (mesmo ID da imagem, novo uso).

## 3. As 66 validadas (resumo por grupo — tabela completa no índice)

### 3.1 Tweet Tipo 1 — lote o dono 01/12 (V01–V07, 720x1280)
Foto do perfume em círculo dourado + frase + notas + preço. Postadas: Yara Rosa (V01, 02/12 19:20), Good Girl (V02, 01/12 13:20), Khamrah Dukhan (V06, 02/12 09:20), 212 VIP Rosé (V07, 01/12 09:20). Prontas sem data: Bad Man Elixir (V03), Royal Blend Nero (V04), Libre Intense (V05).

### 3.2 Tweet stories 29/11 (V08–V11, 720x1280)
Flower (V08 — tentativa 02/12 07:20 falhou por limite 429, sem confirmação no ar), J'adore (V09), Lira (V10) — prontas; Sauvage (V11 — postado 05/12 19:20).

### 3.3 Bom dia / boa noite (V12–V17, V25–V26, V31–V32, V35–V38, 720x1280)
Bom dia J'adore 01/12 (V12, postado), La Nuit Trésor tweet (V13 — **não postado**, boa noite 01/12 cancelada), Fame Couture (V15), Le Male Couture (V16), Légère (V25), Angel Estrela (V26), Asad Bourbon (V31), Borboleta (V32), Polo Blue (V35 — agendado, sem confirmação), 212 VIP Black (V36), Olympéa (V37), Bombshell (V38) — agendados 06/12.

### 3.4 Diárias 02–05/12 (V14, V18–V24, V27–V30, V33–V34, 720x1280)
Verdade La Nuit (V14), Curiosidade C1.7 capa+explicação (V18–V19), lançamento Nero 5 stories (V20–V24), Eros Men (V27), Bleu (V28), aviso Lote 2 (V29), Scandal Honey (V30), Baccarat Rouge 540 (V33), Angel (V34) — todas postadas.

### 3.5 Séries (V39–V53)
5 Verdades reescritas 05/12: stories 1080x1920→720x1280 (V39–V44) + tweet compacto (V45–V50) — agendadas 06/12 13:20. Bruna Burberry Her partes 1, 2 e 4 (V51–V53) — **parte 3 FALTA** (sendo refeita); série incompleta, não vai ao ar sem a 3.

### 3.6 Conselhos novos (V54–V58, 720x1280)
5 stories (C1–C5 reescritos 05/12), QC 0 falhas — **aguardar decisão do dono antes de postar** (o carrossel está bloqueado por 2 fotos; os stories estão completos).

### 3.7 Invictus Victory (V59–V61, 720x1280, orig. 1080x1920)
Integrado (V59), simples (V60) e padrão J'adore (V61) — prontos sem data, nunca postados na MiMi.

### 3.8 Conversões 9:16 — J'adore e Chants Tenderina (V62–V66, 720x1280)
- **V62 J'adore capa**: crop central 9:16 da capa v5 — título, frasco, pêra, jasmim e frase intactos (conferido visualmente).
- **V63 J'adore foto real**: foto real bc-007.jpg em 9:16 com o fundo da própria foto estendido (técnica `estender_fundo`, filme v4) — frasco inteiro, sem deformar, sem colagem.
- **V64 Chants Tenderina capa**: capa v5 em 9:16 com o fundo estendido (crop cortaria o título) — caixa e frasco inteiros.
- **V65 Chants Tenderina foto real**: foto real bc-1793822269839.jpg em 9:16, fundo estendido — caixa e frasco inteiros.
- **V66 Bom dia café+baunilha**: referência validada 05/12 em 9:16 — topo estendido do próprio bokeh, base no tom da madeira; texto intacto.

## 4. Como reutilizar uma story

1. Escolher a imagem em `validados/` pelo ID (V01–V66) e conferir o status no índice.
2. Conferir `POSTADOS.md/.json` (não pode repetir uso postado) e o catálogo (preço/estoque da imagem — se o perfume esgotou depois, a story com preço **não** volta; sem preço + CTA WhatsApp, ou não usa).
3. Copiar o arquivo de `validados/` (nunca editar o original em `stories/` ou `rascunhos/`).
4. Postar pelo cron do slot com o marcador de aprovação do dia (stories não agendam com `--publish-at` — Meta One).
5. Registrar o novo uso em `POSTADOS.md/.json`.

## 5. Como incluir uma story nova no banco

1. A imagem precisa ter passado no `qc_check.py --tipo story` com **0 falhas** (metadados MiMi via `--fix` se só o EXIF falhar).
2. Copiar/gerar a versão 720x1280 em `validados/` com o próximo ID (V67…), via `build_validados.py` (acrescentar a linha no `ITEMS`).
3. Acrescentar a linha na tabela do índice e no §3 desta skill, com perfume, formato, status e uso.
4. Se a imagem for 4:5 ou quadrada: **crop central** se nada importante for cortado (conferir visualmente); senão, **extensão do fundo da própria foto** (`estender_fundo`) — nunca foto colada sobre fundo, nunca fundo desfocado (Regra nº 2, colagem reprova).

## 6. NÃO usar (catalogado para não se perder)

- 5-verdades antigas (`stories/5-verdades/`, capa + 1–3): **substituídas** pela reescrita 05/12 (V39–V44).
- Enquete (`gerados/novos-criativos/enquete/story-01-enquete.jpg`): QC ok, mas piloto **NÃO APROVADO pelo dono (05/12 20:54)**.
- Boa noite La Nuit (`gerados/boa-noite-la-nuit/boa-noite-60-30-10.jpg`): **cancelada** 01/12 pelo dono; nem é story (1080x1350).
- Capas de reel (Euphoria, Morning Routine J'adore, Coco Natal): não são stories.
- `reprovadas/` (La Nuit, 3 tentativas): rótulo garbled / fundo dia — nunca usar.

Ver também: `stories-tweet` (como montar Tweet Tipo 1), `tweet` (formato), `mitos-verdades` (séries 5 verdades/mentiras), `carrossel-conselhos` (conselhos), `series-tematicas` (padrão J'adore e séries), `qc` (checker + `--fix`), `postados` (registro de uso).

## Enriquecimento operacional (13/12/2026)

### Reutilizar do banco sem postar o passado de novo
1. Status manda: conferir índice + POSTADOS no dia — contagens e status de 05/12 envelhecem; `postado` não volta igual, `agendado` não se usa antes do slot, `pronto sem data` entra no próximo slot livre do mesmo tipo com marcador do dia.
2. Reconferir o perfume no catálogo: story com preço de perfume que esgotou não volta; ou refaz sem preço + CTA WhatsApp, ou não usa. Preço/ml da imagem contra o catálogo atual, sempre.
3. Série incompleta não vai ao ar (Bruna sem parte 3), substituída/cancelada/reprovada não volta (5-verdades antigas, enquete piloto, La Nuit) — §6 é lista de bloqueio, não de sugestão.
4. Copiar de `validados/` sem editar o original; registrar novo uso no POSTADOS com mesmo ID e nova data.

### Exemplo da casa
V64/V65 Chants Tenderina (100ml, R$250, em estoque — conferir catálogo no dia): reutilizável só se status livre e estoque confirmado; a conversão 9:16 com fundo estendido da própria foto é o padrão, crop que corta título/frasco não entra.

### Erros a evitar
- Crop central cortando título, frasco ou frase; foto colada sobre fundo ou fundo desfocado (Regra nº 2).
- Story nova no banco sem `qc_check.py --tipo story` 0 falhas, sem ID próximo ou sem linha no índice.
- Agendar story com `--publish-at` como se a API suportasse; duplicar marcador + agendamento.

### Aceite
ID, status, estoque e slot conferidos no dia, QC 0 falhas, uso registrado no POSTADOS.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
