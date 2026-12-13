---
name: postados
description: Banco do que já foi postado ou agendado pela MAISON de MiMi — consultar antes de criar qualquer post para não repetir tema ou perfume.
---

# POSTADOS — MAISON de MiMi (@maison.demimi)

**REGRA ANTI-REPETIÇÃO (Elton, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Ponteiro: o banco do que foi postado/agendado vive em `~/workspace/qc/POSTADOS.md` + `~/workspace/qc/POSTADOS.json` (cópias canônicas). Consultar lá antes de criar qualquer post, para não repetir perfume nem tema, e registrar cada post novo lá. Esta página existe só para o caminho continuar válido — o espelho antigo estava desatualizado (59 itens, 30/11/2026) e foi substituído pelo ponteiro (P2, 02/12/2026). O acerto das divergências de contagem entre POSTADOS.md e POSTADOS.json é tarefa separada.

## 1. O que é

O banco de tudo o que a loja já postou ou agendou (perfume, tipo, tema, data e horário) — a referência de não-repetição.

## 2. Quando usar

Antes de criar ou agendar qualquer post; depois de postar, para registrar o post novo.

## 3. Como usar

1. Consultar `~/workspace/qc/POSTADOS.md` ou `POSTADOS.json` e responder: este perfume já foi postado neste formato? Este tema já saiu nesta semana? Este perfume já saiu nos últimos 7 dias?
2. Se sim a qualquer uma, trocar perfume, formato ou semana — exceto com aprovação expressa do Elton.
3. Depois de postar, registrar o post novo no banco (novo item no JSON e nova linha na tabela do MD), com id, tipo, perfume(s), tema, formato, data/horário, status e pasta de referência no QC.

**Contagem verificada 05/12/2026:** `POSTADOS.json` (autoritativo) tem `total_itens` 139. Atenção: o cabeçalho do `POSTADOS.md` diz 115 — divergência de contagem entre MD e JSON, cujo acerto é tarefa separada (o MD não é deste grupo).

## 4. Regras do QC que se aplicam

Regras nº 0–4 (imagem modelo, padrão J'adore, nunca colagem, metadados da MiMi, imagem NÃO se movimenta em vídeo) — texto integral em `~/workspace/qc/REGRAS.md` e `mimi-criativos/BRAND-CONTEXT.md`.

## 5. O que NÃO fazer

- Não criar post sem consultar o banco; não repetir perfume/tema sem checar.
- Não registrar post novo só de cabeça — o banco só vale se for atualizado no dia do post.
- `testes-ab-criativos` — conferir o banco antes de testar variantes (nada de gancho, capa ou CTA já usados).

## Relacionadas

`plano-postagem` (grade) · `testes-ab-criativos` · `catalogo-perfumes` — consultar antes de qualquer criação
