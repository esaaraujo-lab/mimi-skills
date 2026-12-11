---
name: instagram-claude-pesquisa-outliers
description: Método de pesquisa em 3 frentes — outliers da conta, mineração de comentários e descoberta de tendências — com as ferramentas da MiMi, sem API paga. Use quando for descobrir o que está performando acima da média no @maison.demimi ou no nicho de perfume, minerar comentários para linguagem da cliente e ideias, ou montar o briefing semanal de tendências.
---

# Pesquisa de Outliers — instagram-claude/pesquisa-outliers

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc` + `postados`. Fonte do método: `ScrapeCreators/social-media-research-skills` (8.883 estrelas, MIT) — skills `outlier-post-finder`, `comment-mining` e `trend-discovery`. Adaptada em 05/12/2026. **O pacote original NÃO foi instalado e a API da ScrapeCreators NÃO foi contratada** — o original exige `SCRAPECREATORS_API_KEY` paga para qualquer dado; aqui o método foi reescrito para as ferramentas que a MiMi já tem.

## 0. O que mudou na adaptação (o que NÃO veio do original)

| Original (ScrapeCreators) | Versão MiMi |
|---|---|
| API paga ScrapeCreators (`/v2/instagram/user/posts`, `/v1/instagram/user/reels`, `/v2/instagram/post/comments`, `/v1/instagram/reels/trending`…) | `instagram-cli` (ler perfil/posts da própria conta) + `browser.search` + leitura de perfis públicos no navegador. **Nenhum endpoint pago, nenhuma chave.** |
| 27+ plataformas (TikTok, YouTube, X, LinkedIn, Reddit…) | Só Instagram — é onde a MiMi vende. TikTok/YouTube só entram como inspiração de formato via `browser.search`, nunca como dado medido. |
| Amostras grandes (20+ posts por conta, paginação) | Amostra pequena e manual: o volume da MiMi permite ler — nunca automatizar leitura em massa de conta alheia. |
| Saídas genéricas (tabela de outliers, relatório VOC, trend brief) | Saídas no formato da casa (ver §4): tabela de outliers, relatório de comentários e briefing de tendência, todos terminando em **ideias que viram peça da MiMi** — com perfume real do catálogo, sem marca de designer, CTA "comenta X" proibido (regra 6), anti-repetição em `POSTADOS.md`/`.json`. |

## 1. Frente A — Outlier Post Finder (o que performou acima da média)

**A ideia:** não é ordenar por views. É achar os posts que renderam muito acima do normal **daquela conta** — e explicar o padrão repetível.

1. **Escopo:** conta(s) — a própria @maison.demimi primeiro, depois 4 diretas (mesmo nicho) + 4 adjacentes (mesmo público, outro nicho) + 2–4 grandes (só formato). Janela: últimos 20 posts quando houver; menos de 10 posts = confiança baixa, diga isso.
2. **Coleta:** `instagram-cli` para a própria conta (posts + métricas); perfis alheios, ler no navegador (views/curtidas/comentários visíveis). Guardar o link-fonte de cada post.
3. **Baseline = mediana, nunca média.** Um viral distorce a média; a mediana é o "dia normal" da conta. Calcular por conta e, se houver formatos mistos, separar por formato (reel × carrossel × story).
4. **Pontuação:**
   - `view_lift = views do post / mediana de views`
   - `engagement_lift = engajamento do post / mediana de engajamento`
   - **Outlier enorme:** 5x+ da baseline · **Forte:** 2x–5x · **Leve:** 1,5x–2x
5. **Enriquecer os vencedores:** ler a legenda, o gancho, o formato e os comentários dos top outliers. Não inventar transcrição — citar só o que está visível.
6. **Explicar por que funcionou:** estilo do gancho, tema, formato, gatilho emocional, novidade/oportunidade, prova/autoridade, controvérsia, comentários de confusão/desejo/intenção de compra.

### Saída — tabela de outliers

```markdown
# Outliers: {conta ou nicho}

## Resumo
- Amostra: {n} posts · Janela: {período}
- Baseline: mediana {métrica} = {valor} · Confiança: Alta/Média/Baixa

## Maiores outliers
| # | Post | Data | Métrica | Lift | Por que provavelmente funcionou |
|---|------|------|--------:|-----:|---------------------------------|

## Padrões repetíveis
1. **Nome do padrão** — evidência e exemplos.

## Ganchos para roubar (a forma, não as palavras)
- "Gancho exato da legenda/transcrição"

## Ideias de conteúdo a partir dos outliers
1. … (cada uma com o perfume do catálogo que vai usar)
```

### Armadilhas

- Não chame o post de maior views brutos de melhor outlier quando comparar conta grande com pequena — use o lift contra a baseline de cada conta.
- Não misture métricas de plataformas diferentes numa baseline só.
- Não superestime confiança com menos de 10 posts.
- Respeite a janela pedida — não traga viral antigo se pediram desempenho recente.

## 2. Frente B — Comment Mining (o que a audiência realmente diz)

**A ideia:** minerar comentários públicos para o que as pessoas perguntam, reclamam, querem, não entendem ou repetem — e devolver linguagem da cliente, ideias de conteúdo e objeções para responder.

1. **Fontes:** comentários dos posts da própria @maison.demimi (ler via `instagram-cli`/navegador) + comentários dos outliers da Frente A. Comentário de post público, nunca DM.
2. **Limpeza leve:** tirar spam/duplicata óbvia. **Manter gíria, erro de digitação e palavra emocionada** — é linguagem de cliente. Não normalizar demais as citações exatas.
3. **Classificar cada comentário útil** nestes baldes: perguntas · objeções · reclamações/pontos de dor · elogios · confusão · pedidos/ideias de produto · intenção de compra · controvérsia/debate · piadas/memes/sinais de cultura.
4. **Agrupar temas:** juntar comentários parecidos, pontuar por frequência e intensidade, destacar citação exata por tema. **Um comentário alto não é um padrão** — separe um comentário isolado de um tema repetido.
5. **Virar ação:** ideias de conteúdo, ideias de FAQ, ângulos de copy, ideias de produto, balas de resposta a objeção, notas de venda/atendimento.

### Saída — relatório de comentários

```markdown
# Mineração de Comentários

## Resumo
- Fonte(s): {links} · Comentários analisados: {n} · Confiança: Alta/Média/Baixa

## Principais temas
| Tema | Tipo | Frequência | Intensidade | Citação representativa |
|------|------|----------:|------------|------------------------|

## Perguntas da audiência
- "…"

## Objeções e preocupações
- **Objeção:** … — Evidência: "…" — Ângulo de resposta: …

## Sinais de intenção de compra
- "…"

## Linguagem exata para reutilizar
- "…"

## Ideias de conteúdo a partir dos comentários
1. …
```

### Guardrails

- Rotule o tamanho da amostra e a confiança. Não afirme sentimento de mercado amplo a partir dos comentários de um post só.
- Não inclua dado pessoal identificável além do que já é público e necessário.
- Não trate comentário de bot/spam como sinal da audiência.
- Não achate comentários em "sentimento genérico" — o valor está nas perguntas, objeções e palavras exatas.

## 3. Frente C — Trend Discovery (o que está subindo no nicho)

**A ideia:** achar tendências que valem ação — e separar evidência real de "isso está bombando" vago.

1. **Definir:** nicho (perfume árabe/importado), região (Brasil), plataforma (Instagram), urgência (esta semana / este mês).
2. **Puxar de 2–4 fontes:** `browser.search` (tema + "trending"/"viral" + data), explorar Instagram no navegador (reels em alta no nicho, hashtags), posts dos outliers da Frente A, e o que os comentários da Frente B estão repetindo.
3. **Normalizar a evidência:** URL do post, criador, métrica, data, tema, som/hashtag se houver.
4. **Agrupar em tendências** por tema, formato, gancho, som, meme ou problema da audiência.
5. **Ranquear por força da evidência e relevância**, não por views brutos.
6. **Traduzir cada tendência em ideia que a MiMi consegue de fato fazer** (perfume real, foto real, voz da Fabiana).

### Saída — briefing de tendência

```markdown
# Briefing de Tendências: {nicho} — {data}

## Tendências que valem ação
| Tendência | Plataformas | Evidência | Por que importa | Ângulo de conteúdo |

## Sons / Hashtags / Formatos
- …

## Posts de exemplo para estudar
- [título/gancho](url) — por que importa

## Ideias de conteúdo
1. …

## Ressalvas
- Só dado público.
- Evidência de tendência é direcional salvo se repetida em várias fontes.
```

### Armadilhas

- Não chame algo de tendência a partir de um post só, salvo se pediram só exemplos.
- Não ignore a região — tendência de TikTok/Instagram pode ser muito específica de país.
- Não recomende entrar numa tendência que não cabe na marca ou na audiência da MiMi.
- **Gancho do momento, não genérico** (ordem do Elton, 05/12): Natal, verão, fim de ano — o gancho tem que ser o do momento, e gancho repetido reprova.

## 4. Como as 3 frentes se encadeiam

```
trend-discovery  →  o ângulo (o que está subindo)
outlier-post-finder  →  quais execuções desse ângulo já performaram acima da média
comment-mining  →  as palavras exatas da audiência + objeções
pesquisa-reels-virais  →  o molde frame a frame + a versão MiMi
ganchos-virais  →  o gancho entra no banco da casa (nunca copiado tal qual)
```

**Cadência:** Frente A + B junto com a pesquisa mensal de `instagram-claude/viral` (1x/mês); Frente C semanal, no planejamento da semana (`instagram-claude/plano`). Nada disso posta nada — tudo vira rascunho para o `qc` e aprovação do Elton.

## 5. Regras da MiMi (valem por cima do método)

- Perfume real do catálogo, sem marca de designer, sem preço se esgotado (Regra nº 0, nº 1).
- CTA "comenta X que eu te mando" **PROIBIDO** (regra 6) — CTA é salvar / marcar uma amiga / WhatsApp (11) 95854-6078.
- Anti-repetição: conferir `~/workspace/qc/POSTADOS.md` + `POSTADOS.json` antes de propor qualquer ideia — gancho, texto, cor ou CTA já usados não voltam.
- Só dado público; só leitura; nada de baixar MP4 de terceiros sem necessidade; nunca seguir/curtir/comentar/postar na conta de ninguém.
- Não prometer o que a evidência não prova: com 133 seguidores, "provado pelos números da MiMi" não existe — a prova é o múltiplo de outlier externo + a aprovação do Elton.

---

**Fonte do método:** `ScrapeCreators/social-media-research-skills` (MIT) — skills `outlier-post-finder` (baseline por mediana, lift 5x/2x/1,5x), `comment-mining` (baldes de classificação, relatório VOC) e `trend-discovery` (briefing com tabela de evidências). O pacote e a API paga **não** foram usados; só o método foi adaptado às ferramentas da MiMi.

Ver também: `instagram-claude/viral` (pesquisa mensal + `swipe.py`), `instagram-claude/pesquisa-reels-virais` (molde frame a frame + versão MiMi), `instagram-claude/plano` (plano da semana), `ganchos-virais` (banco de 33), `postados` (não repetir).
