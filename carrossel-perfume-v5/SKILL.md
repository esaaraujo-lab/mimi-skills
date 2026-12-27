---
name: carrossel-perfume-v5
description: Carrossel v5 por perfume da MAISON de MiMi — 4 slides (capa, notas, detalhe, causa) no padrão J'adore, 1080x1350, a partir da foto real do produto.
---

# Carrossel v5 por Perfume — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo dono para `~/workspace/qc/` são APROVADAS e são o padrão de referência.

## 1. O que é

Carrossel de feed 1080x1350 (4:5), 4 slides — capa, notas, detalhe, causa — no padrão J'adore, a partir da foto real do produto.

## 2. Quando usar

Quando há foto real do produto e dados verificados (nome, notas, gênero, ml, fixação, preço se em estoque) e o post é um carrossel de feed de um perfume. Sem foto modelo, não usar — parar e avisar (Regra nº 0).

## 3. Como usar

### Formato


- **Carrossel feed 1080x1350 (4:5), JPEG.** É o formato de todas as imagens recebidas deste tipo.
- Estrutura aprovada: **4 slides** — 1 capa, 2 notas, 3 detalhe, 4 causa. Não é 7 slides: os encaminhamentos diziam "carrossel v5 (7 slides) + vídeo/Reel", mas **chegaram só os slides 1–4 e nenhum vídeo** para cada perfume. Não inventar slides 5, 6 e 7 nem o vídeo.

### Estrutura slide a slide (exemplo completo: J'adore)


Referência: `~/workspace/qc/carrossel/jadore/` (4 imagens).

- **Slide 1 — Capa:** nome "J'adore" em serifada grande no topo, frasco centralizado sobre placa de pedra bege, fundo bege claro com luz suave, pêra à direita e jasmim branco à esquerda, frase em itálico embaixo — "O cheiro suave que abraça e fica" — e "MAISON de MiMi" no rodapé. Frasco: gargalo dourado anelado, tampa esfera de vidro, suco dourado claro, rótulo "BRAND COLLECTION No. 007" legível, sem distorção, sem corte, sem duplicação.
- **Slide 2 — Notas:** fundo bege liso, "AS NOTAS" com TOPO (Pêra · Melão · Magnólia / Pêssego · Mandarina · Bergamota), CORAÇÃO (Jasmim · Lírio-do-vale · Tuberosa / Freesia · Rosa · Orquídea · Ameixa), FUNDO (Almíscar · Baunilha / Cedro · Amora), e no rodapé "Feminino · EDP 25ml / Fixação de até 8 horas".
- **Slide 3 — Detalhe:** close do frasco, sem texto, fundo bege, jasmim ao redor.
- **Slide 4 — Causa:** "O QUE ELA CAUSA" + "Suave como um abraço, presente o dia todo."

Os outros perfumes seguem a mesma estrutura de 4 slides, trocando apenas: nome do perfume, notas (topo/coração/fundo), elementos das notas no cenário (no J'adore: pêra e jasmim; nos outros, os elementos das notas daquele perfume), frase da capa, e os dados do rodapé (gênero, ml, fixação, preço — só com dados verificados).

### Sistema visual


- Fundo bege claro e limpo, luz suave, sombra leve e coerente; frasco integrado à cena (Regra nº 2).
- Tipografia: nome do perfume em serifada grande no topo; frase da capa em itálico embaixo; "MAISON de MiMi" sempre no rodapé; "AS NOTAS" e "O QUE ELA CAUSA" em caixa-alta.
- Elementos das notas bem sutis no fundo/cenário, nunca roubando o foco do frasco.

### Referências em ~/workspace/qc/


`~/workspace/qc/carrossel/<perfume>/` — 4 imagens cada (slides 1–4), exceto Bareeq (3):

| Perfume | Pasta | Recebido |
|---|---|---|
| J'adore | `carrossel/jadore/` | 4 |
| Chants Tenderina | `carrossel/chants-tenderina/` | 4 |
| Coco | `carrossel/coco/` | 4 |
| Qaed Al Fursan | `carrossel/qaed-al-fursan/` | 4 |
| Gold 1 Million | `carrossel/gold-1-million/` | 4 |
| Badee Al Oud | `carrossel/badee-al-oud/` | 4 |
| Classique Femmale | `carrossel/classique-femmale/` | 4 |
| Al Noble Ameer | `carrossel/al-noble-ameer/` | 4 |
| Allure | `carrossel/allure/` | 4 |
| Ameerat Al Arab | `carrossel/ameerat-al-arab/` | 4 |
| Delina | `carrossel/delina/` | 4 |
| Sultan (Afeer Asad Sultan / ASAD Elixir) | `carrossel/sultan/` | 4 |
| Lira | `carrossel/lira/` | 4 |
| Chance (Brand Collection No. 031) | `carrossel/chance/` | 4 |
| Bareeq Al Dahab | `carrossel/bareeq-al-dahab/` | 3 (capa, notas, detalhe — falta a causa) |

Dados verificados fora do carrossel (não inventar os demais): Qaed Al Fursan R$260, 90ml (ver skill `reels-narrados`); Bareeq Al Dahab R$257, 100ml, laranja/bergamota/oud.

Dados vigentes: `CATALOGO.json` — 105 produtos (44 em estoque, 61 esgotados), coleta 08/12/2026 10:13 UTC (0 faltas); `POSTADOS.json` — 217 itens. Conferir sempre lá, nunca usar contagens de memória.

### Como criar um novo carrossel v5


1. Pedir ao dono: foto real do produto (imagem modelo), nome, número da Brand Collection, notas (topo/coração/fundo), gênero, ml, fixação, preço e a frase da capa. Sem a foto modelo, parar e avisar.
2. Storyboard em 4 beats (capa, notas, detalhe, causa) antes de gerar qualquer imagem.
3. Gerar as 4 fotos a partir da foto modelo, no padrão J'adore, sem texto na imagem gerada.
4. Compor o texto no builder da equipe, conferir ortografia, preço, ml e número.
5. Aplicar os metadados da MiMi (Regra nº 3), conferir contra o J'adore, e enviar ao dono para aprovação. Nada é publicado sem ele aprovar.
6. Se faltar algum dado (notas, preço, frase), perguntar ao dono — nunca inventar.

## 4. Regras do QC que se aplicam


- **Regras nº 0–4 do QC:** imagem modelo, padrão J'adore, nunca colagem, metadados da MiMi, imagem não se movimenta em vídeo — ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` (§0, §1, §9, §7/§10) e na skill `qc` antes de criar. Ver o exemplo completo abaixo.
- Nunca inventar frasco, notas, ml ou preço. Nunca publicar sem aprovação do dono.

## 5. O que NÃO fazer


- Frasco distorcido, torto, cortado, tampa/rótulo errado ou ilegível, número da Brand Collection errado.
- Fundo fora do bege claro e limpo, luz dura, sombra pesada, cenário poluído, colagem (Regra nº 2).
- Elementos das notas errados ou ausentes; tipografia fora do padrão; erro de ortografia, preço, ml ou fixação diferentes do aprovado.
- Metadado de IA ou metadados da MiMi ausentes (Regra nº 3).
- Slides 5–7 ou vídeo "completados" por invenção — se não chegaram, o carrossel tem 4 slides e isso é registrado, não preenchido.
- 9PM v5 — recusado pelo dono no cartão de 01/12/2026: não agendar, não postar, não usar como referência.


Ver também: nota única do viral da semana em `~/workspace/custom-skills/viral-mundial/SKILL.md` (seção "Nota — O que viralizou esta semana (24–30/11/2026)").
Ver também: `video-remotion` (a espinha v5 — capa → notas → causa → CTA — em reel programático) e `motion-design` (o movimento da peça, antes de executar).

## Enriquecimento operacional (13/12/2026)

### Montar um v5 novo sem perguntar o óbvio
1. Ficha pelo slug no catálogo: notas topo/coração/fundo, gênero, ml, fixação, preço e estoque. Sem notas no catálogo (7 produtos): slide 2 não inventa nota — sensação/ocasião ou perguntar ao dono. Esgotado: nenhum preço em slide, legenda ou narração; CTA DM/WhatsApp.
2. POSTADOS: perfume já teve v5? Gancho/frase/cor já usados? Reusar formato exige gancho, textos, cores e CTA novos; visual J'adore é régua, não molde — padrão visual novo por peça, gancho do momento.
3. Storyboard 4 beats: capa (nome serifada, frasco inteiro integrado, frase-causa dele ≤8 palavras), notas (3 blocos do catálogo, rodapé gênero/ml/fixação), detalhe (close sem texto, rótulo legível), causa ("O QUE ELA CAUSA" + sensação, CTA único aqui). Preço só no slide do perfume, em estoque.
4. Rota Python da foto real (`imagem-python`); cena nova por IA só com ordem do dono, hero conferida antes do lote (`foto-produto`). Elementos de nota sutis e só os das notas reais dele (J'adore: pêra e jasmim; outro perfume, os dele).
5. Builder reproduzível, texto composto fora da geração, metadados MiMi, `qc_check.py --tipo carrossel` 0 falhas, olhar os 4 slides no celular, aprovação/semana aprovada, POSTADOS com gancho e paleta.

### Lacunas nomeadas, nunca preenchidas
Bareeq tem 3 slides no QC (falta causa): entregar 3 sinalizando ou produzir a causa da foto real com aprovação — não inventar slide 5–7 nem vídeo que não chegou. 9PM v5 recusado pelo dono: não agendar nem usar de referência.

### Erros a evitar
- Frasco cortado/distorcido, número Brand Collection errado, elemento de nota errado, ortografia/preço/ml divergentes do catálogo.
- Colagem, texto na imagem gerada, metadado de IA, frase de outro perfume (a do J'adore é dele).
- Comando 30 monta o roteiro; esta skill é o critério de aceite.

### Aceite
4 slides completos ou lacuna declarada, dados do catálogo, QC 0 falhas, legenda voz Fabiana + 4 links.

### Padrão visual adotado (24/12/2026)
Slides seguem o padrão oficial em `mimi-criativos` § Padrão ADOTADO: elementos das notas em cena, fundido ao ambiente, fundo/cor alternando a cada slide (nunca repetir consecutivo, registrar no POSTADOS), texto sempre visível. Exemplo aprovado: pack Sapatinho bc-124, carrossel 01-v5.

## Mescla dupla nota-cor (27/12/2026)
Este formato aceita a camada dupla nota-cor (`viral-diario-mimi`
tipo 27.1, paletas em `sistema-cores-60-30-10`): capa/notas/detalhe/causa com amostra nomeada e grade da dupla. Texto só
topo, frasco real apoiado/integrado, preço nunca em tela, nunca
repetir dupla em slides seguidos.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
