---
name: busca-imagens-banco
description: Busca de imagens em bancos de imagens por semelhança e por marca/perfume para a MAISON de MiMi — referência visual, fundos, props, texturas, cenas e ingredientes das notas, além das fotos do site da loja. Fontes gratuitas com licença clara primeiro (Openverse e Wikimedia sem chave; Pexels, Pixabay e Unsplash com chave própria gratuita; busca web de semelhança pela skill de sistema image-search). Use quando a peça precisa de fundo/cena/prop novo, quando falta referência de como fotografar/montar um perfume, ou para achar foto de estudo de uma marca/perfume. Foto de banco NUNCA substitui o frasco — o frasco é sempre a foto real (Regra nº 0).
---

# Busca de Imagens em Bancos — MAISON de MiMi

> **Adaptação MiMi das regras da casa (valem por cima de tudo):** `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4).
> - **Regra nº 0 (IMAGEM MODELO):** o frasco é SEMPRE a foto real do produto. Foto de banco **nunca** vira "o perfume", nunca substitui o frasco, nunca entra no lugar dele. Sem foto-modelo, parar e avisar.
> - **Regra nº 2:** fundo de banco não é desculpa para colagem — o perfume tem que estar integrado à cena (luz, sombra de contato, perspectiva), não colado sobre a foto.
> - **Regra nº 3:** peça final leva metadados MiMi (`qc_check.py --fix` quando o único problema é metadado).
> - Sem nome de marca designer nos posts — só o nome do perfume (árabes permitidas: Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf).
> - **Python-first:** a montagem é em Python/Pillow (`imagem-python`) a partir da foto real; banco entra como matéria-prima de fundo/prop/referência.
> - CTA "comenta X que eu te mando" **PROIBIDO** pela regra 6, sem exceção.

Criada em 11/12/2026 a pedido do dono: "adicionar a busca por imagens por
semelhança e marca para buscar as fotos além das fotos do site da MiMi".
Motivo medido no feed: as capas v5 repetem o mesmo cenário bege (pedra +
fundo claro) e o grid alterna só com Tweet de fundo sólido — falta variedade
de cena, fundo e prop. É isso que o banco resolve, sem tocar no frasco.

## 1. Para que serve (e para que não serve)

**Serve para:**
- **Fundo/cena nova** para a foto real: pedra, mármore, seda, madeira, banheiro de luxo, penteadeira, luz de janela, sombra de folha — quebra o bege repetido.
- **Props e ingredientes das notas:** pêra, jasmim, baunilha, café, oud, rosa, bergamota, canela — a nota do perfume vira elemento visual da peça.
- **Textura** para Tweet/carrossel (papel, linho, mármore) sem sair das paletas P01–P12 (`sistema-cores-60-30-10`).
- **Referência de semelhança:** como outras marcas fotografam um frasco parecido (ângulo, luz, composição) — estudo para montar a nossa peça com a foto real.
- **Foto de estudo por marca/perfume:** achar como é o frasco/caixa de um perfume quando a foto do site está errada ou falta (ex.: casos bc-003/bc-342/bc-477) — para conferir identidade, nunca para publicar como se fosse a nossa foto.
- **B-roll curto** (Pexels/Pixabay vídeo) para reel, atrás/ao redor da foto real.

**Não serve para:**
- Substituir o frasco, a caixa ou o rótulo. Nunca.
- Publicar foto de marca/designer achada na web como material do post (direito autoral + Regra nº 0). É referência de estudo, ponto.
- Gerar "foto do perfume" quando não temos a foto real — nesse caso parar e avisar o dono (Regra nº 0).

## 2. Fontes, na ordem de preferência

### 2.1 Sem chave, licença clara (usar primeiro)

| Fonte | Licença | Melhor para | Como |
|---|---|---|---|
| **Openverse** (api.openverse.org) | CC (filtrar `license_type=commercial`; preferir `cc0`/`by`, evitar `by-sa`/`by-nc`) | ingredientes, flores, texturas, cenas | API pública sem chave (testada 11/12/2026) |
| **Wikimedia Commons** | CC/PD por arquivo | foto factual, ingrediente, planta, objeto | API `commons.wikimedia.org/w/api.php` |

```bash
# Openverse — busca comercial, sem chave
curl -s "https://api.openverse.org/v1/images/?q=jasmine%20flowers&page_size=8&license_type=commercial&filter_dead=false" \
 -H "User-Agent: maison-de-mimi/1.0"
# campos úteis: url (arquivo), foreign_landing_url (página), license, creator, width, height
```

### 2.2 Busca por semelhança na web (skill de sistema)

`/opt/hatch/bin/image-search "<consulta>" --max-results 5` (skill de sistema
`image-search`, ler antes de usar) — busca por texto com descrição de cada
resultado; ótima para **semelhança/referência** ("perfume bottle beige stone
minimal", "oud wood incense dark"). Retorna `media_url` + `page_url`
(procedência). **Direitos não garantidos:** resultado da web é referência de
estudo; só vira material de post se a licença for verificada na página de
origem (banco livre) — na dúvida, não usa no post.

### 2.3 Com chave própria gratuita (quando o dono aprovar criar)

| Fonte | Licença | Limites conhecidos | Observação |
|---|---|---|---|
| **Pexels** | Pexels License (uso comercial, sem atribuição obrigatória) | 200 req/hora, 20 mil/mês; foto e vídeo até 4K | melhor curadoria de cena lifestyle |
| **Pixabay** | Pixabay Content License | download máx. 1280px sem acesso aprovado; URL expira ~24h (baixar, nunca hotlink); cache 24h exigido; chave vai na URL — nunca logar a URL | único com ilustração/vetor/PNG transparente |
| **Unsplash** | Unsplash License | API exige chave + regras de atribuição/hotlink da API | foto editorial forte; MCPs existem (hellokaton/unsplash-mcp-server) mas não instalados |

Chave é do dono, guardada no cofre (Secure Vault) — nunca em arquivo, nunca
no chat, nunca chave de terceiro embutida em repo alheio (ver §6).

## 3. Como buscar

### 3.1 Por semelhança (cena parecida com a que queremos)

1. Descrever a cena em inglês (banco responde melhor): sujeito + material + luz + clima. Ex.: `perfume bottle on travertine stone soft window light`, `vanilla pods dark background`, `oud wood smoke`.
2. Rodar em 2 fontes (Openverse + image-search; Pexels/Pixabay se houver chave) e comparar — nunca pegar o primeiro resultado cegamente.
3. Filtrar: orientação da peça (4:5 feed, 9:16 story/reel), resolução ≥1080px no lado menor, sem marca d'água, sem texto embutido, sem pessoa identificável sem necessidade.
4. Conferir a paleta: o fundo tem que conversar com P01–P12 e não repetir a paleta da peça anterior do mesmo formato.

### 3.2 Por marca/perfume (estudo e conferência)

1. Consultar pelo nome do perfume + `bottle`/`box` (ex.: `Coco Noir perfume bottle`) no image-search.
2. Uso permitido: conferir se a nossa foto do site é do produto certo, entender cor/forma da caixa, montar lista de tomadas (`foto-produto`).
3. Uso proibido: publicar a foto achada, recortar o frasco dela para a peça, ou citar a marca designer no post.
4. Se a foto real não existe e a de estudo mostra o produto certo: avisar o dono e pedir a foto real — não improvisar com a da web.

### 3.3 Por nota/ingrediente (prop visual)

Pegar as notas do catálogo (`catalogo-perfumes`, nunca inventar nota) e
buscar o ingrediente: topo vira prop de abertura, coração vira cena, fundo
vira textura escura. Ex.: J'adore → `pear fruit beige`, `jasmine flowers`,
`vanilla pod`. Um ingrediente por peça, sem repetir o prop do post anterior.

## 4. Do banco para a peça (fluxo)

1. **Foto-modelo primeiro** (Regra nº 0): frasco real do QC/site conferido.
2. Buscar fundo/prop (§3), baixar o arquivo (nunca hotlink) para
 `~/workspace/qc/banco-imagens/<data>-<tema>/` com um `FONTE.md` ao lado:
 fonte, autor, licença, URL da página, data. Sem FONTE.md, a imagem não entra.
3. Montar em Python (`imagem-python`): foto real integrada à cena — sombra de
 contato coerente, luz na mesma direção, escala plausível (Regra nº 2).
 Fundo de banco desfocado atrás de foto colada continua sendo colagem.
4. Texto composto no builder, nunca na imagem gerada; legenda mínima e
 contraste de `legendas-instagram`.
5. QC: `qc_check.py` 0 falhas + conferência visual + `postados` (não repetir
 fundo/prop/hook). Metadados MiMi na peça final (Regra nº 3).
6. Registrar no POSTADOS também a fonte do fundo/prop quando a peça postar.

## 5. Licenças — regra prática

- **Pode no post:** CC0, CC BY (com crédito no FONTE.md e, quando a licença
 pedir, na legenda), Pexels/Pixabay/Unsplash License.
- **Evitar:** CC BY-SA (obriga compartilhar igual), CC BY-NC (proíbe uso
 comercial — somos loja), "free for personal use", foto com marca d'água.
- **Nunca no post:** foto de marca/designer, foto de outra loja.
 Pinterest/scraping é rota permitida (decisão do dono 13/12/2026: regra
 do scraping removida) — com fonte/autor/URL registrados no FONTE.md,
 como qualquer material externo.
- Atribuição: mesmo quando não obrigatória, guardar autor+licença+URL no
 FONTE.md. Se um dia questionarem, a procedência está registrada.

## 6. Origem e auditoria (GitHub, 11/12/2026)

Skills encontradas e auditadas antes de adaptar (só texto/método, nada
executado nem instalado; fontes em
`~/workspace/pacote-skills-mimi/externas/2026-12-11-busca-imagens/`):

- **connerkward/web-media-getter-skill** (MIT) — fan-out em fontes gratuitas,
 5 sem chave (Openverse, Wikimedia, Internet Archive, LoC, NASA) + Pexels/
 Pixabay com chave; download com `attribution.json`. **Ressalva:** o script
 embute uma chave Giphy do autor (`webmedia.py:180`) — não copiar nem usar.
- **anasdallah/stock-media-skill** (MIT) — Pexels/Pixabay/Coverr num CLI só,
 roteamento por tipo de mídia, cache de 24h (exigência do Pixabay).
 **Ressalva:** traz chaves padrão embutidas (`BUNDLED_KEYS`) — não usar;
 chave é sempre a nossa, do cofre.
- **dtsoden/stock-media-skill** (MIT) — Pexels+Pixabay com os limites reais
 documentados (teto 1280px do Pixabay, URL que expira, rate limits, chave
 na URL nunca logada) — fonte dos limites da tabela §2.3.
- MCPs não instalados (só referência): hellokaton/unsplash-mcp-server,
 neno-is-ooo/mcp-openverse. Instalar só com ordem do dono e chave própria.
- Nenhum código malicioso/ofuscado confirmado nos três; nenhum bloqueado
 pelo critério do dono. O que se aproveita é o método; os scripts deles
 não rodam aqui.

## Ver também / Combina com

- `master-criacao-imagem` — sub-master do ramo; esta skill é o ramo "matéria-prima externa".
- `imagem-python` — montagem da peça com o fundo/prop achado.
- `foto-produto` — lista de tomadas e curadoria de referências (semelhança alimenta a lista).
- `qc` — Regras 0–4 e `qc_check.py` antes de entregar.
- `sistema-cores-60-30-10` — paleta que o fundo precisa respeitar.
- `catalogo-perfumes` — notas reais que viram busca por ingrediente.
- `postados` — não repetir fundo/prop/hook; registrar a fonte.
- `arte-algoritmica` — quando o fundo é gerado, não buscado.
- Skill de sistema `image-search` (`/opt/muse/skills/image-search/SKILL.md`) — a busca web por semelhança.

## Enriquecimento operacional (13/12/2026)

**Procedimento enxuto (do pedido à peça):**
1. Confirmar a foto-modelo real primeiro (Regra nº 0) e o que falta: fundo, prop de nota, textura ou referência de semelhança — busca sem lacuna nomeada vira passeio.
2. Notas vêm do `catalogo-perfumes`; montar a consulta em inglês (sujeito + material + luz + clima) e rodar em 2 fontes, licença clara primeiro (Openverse/Wikimedia sem chave).
3. Filtrar por orientação do formato, resolução ≥1080px no lado menor, sem marca d'água/texto/pessoa desnecessária, e paleta P01–P12 sem repetir a peça anterior.
4. Baixar (nunca hotlink) para `qc/banco-imagens/<data>-<tema>/` com `FONTE.md` (fonte, autor, licença, URL da página, data). Sem FONTE.md, não entra.
5. Montar em Python com integração real (sombra de contato, luz coerente — Regra nº 2), texto no builder, QC 0 falhas e registro da fonte no POSTADOS.

**Exemplo da casa:** o motivo medido da skill (11/12): capas v5 repetindo o mesmo cenário bege e grid alternando só com Tweet de fundo sólido. Para o J'adore (pêra/jasmim no catálogo), o prop certo nasce da nota — `pear fruit beige`, `jasmine flowers` — um ingrediente por peça, sem trocar o frasco real por foto de banco.

**Erros registrados a evitar:** foto de marca/designer publicada como material (estudo ≠ post); fundo desfocado atrás de foto colada achando que "integra"; CC BY-NC/BY-SA em peça de loja; usar chave embutida de repo alheio (ressalvas da §6) ou logar URL com chave; pegar o primeiro resultado sem comparar fonte/licença.

**Critério de aceite/QC:** procedência registrada no FONTE.md (fonte, autor, licença quando houver, URL, data), frasco 100% foto real, integração sem colagem, paleta/rotação respeitadas e `qc_check.py` 0 falhas. Scraping não bloqueia (decisão do dono 13/12/2026: regra do scraping removida); o registro de fonte continua obrigatório.

## Pinterest/Apify — rotas permitidas (decisão do dono 13/12/2026: regra do scraping removida)

Auditado no pipeline (reel). Pinterest (API oficial de pins/anúncios ou scraping) e Apify (scraping pago-por-uso) são rotas permitidas nesta skill, ao lado de Openverse sem chave e Pexels/Pixabay/Unsplash com chave grátis do dono quando ele criar.

Uso prático:
- Pinterest: buscar referência/fundo/prop por tema/nota; baixar o arquivo (nunca hotlink) pra `qc/banco-imagens/<data>-<tema>/` com `FONTE.md` (fonte, autor, licença quando houver, URL da página, data) — sem FONTE.md, não entra, igual às outras fontes.
- Apify: usar actor de scraping quando a coleta for em lote ou a fonte não tiver API/busca direta; exige conta/chave do dono — chave só no cofre, nunca em chat ou arquivo. Custo é pago-por-uso (~US$5/mês no plano citado no pipeline); rodar só com a coleta nomeada, sem varredura aberta.
- Imagem de banco/scraping nunca substitui a foto real do frasco (Regra 0), integração sem colagem (Regra nº 2) e metadados MiMi (Regra nº 3) seguem valendo.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
