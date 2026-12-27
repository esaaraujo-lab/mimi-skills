---
name: copywriting
description: "Escrever ou reescrever copy da MAISON de MiMi — legenda de post, carrossel, headline, CTA, texto da loja — na voz da Fabiana em 1ª pessoa. Use quando pedir copy, headline, CTA, reescrever um texto ou criticar uma copy. Para anúncio pago Meta/Instagram, ver copy-anuncios. Para o desenho da oferta em si, ver ofertas-promocoes."
---

# Copywriting — MAISON de MiMi

> **Atribuição / licença:** adaptado de `copywriting` v2.3.6 de [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, © Corey Haines) e de `direct-response-copy` de [robpalmer99/claude-code-copywriting-skills](https://github.com/robpalmer99/claude-code-copywriting-skills) (CC-BY-4.0, Rob Palmer). Ideias reaproveitadas, texto reescrito para a MiMi.

## Regras da MiMi (valem por cima de tudo)

- **Fonte única de dados:** `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json` (nome, preço, ml, família, notas, estoque). Nada fora dele: ausente = "não informado". Nunca inventar nota, preço, ml, fixação ou avaliação.
- **Sem marca de designer** em post nenhum; só o nome do perfume. Marcas árabes liberadas: Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf.
- **Sem estoque = sem preço.** Perfume esgotado (`em_estoque_objeto: false`) vai sem preço em lugar nenhum; CTA: "chama no DM ou no WhatsApp (11) 95854-6078".
- **CTA "comenta X que eu te mando" PROIBIDO (regra 6), sem exceção.** Usar salvar, marcar amiga ou WhatsApp.
- **Anti-repetição:** conferir `postados/SKILL.md` (POSTADOS.json) antes de criar — gancho, texto ou CTA já usado não volta. Cada peça tem gancho próprio e gancho do momento (estação, data, tema atual).
- **Voz da Fabiana, 1ª pessoa**, como Moça dos Perfumes. Ler em voz alta: se soa anúncio de shopping, reescreve.
- **Regras de texto:** 1 ideia por slide; frase principal máx. 8 palavras; preço só no slide do perfume; CTA só no último slide (um só); sem jargão sem explicar em 3 palavras.
- **Regra 12 — os 4 links, nesta ordem, em TODA postagem:** 1. instagram.com/maison.demimi · 2. fabiana.eu.org · 3. facebook.com/marketplace/profile/100008582951979/ · 4. facebook.com/mimi.mimostore.

## Antes de escrever

Perguntar (ou assumir e declarar) se faltar:

1. **Peça:** legenda, carrossel, headline, texto da loja, story? Qual a ação única esperada (chamar no WhatsApp, salvar, ir à loja)?
2. **Público:** quem é, o que procura (presente, uso próprio, ocasião), objeções ("é caro?", "será que fixa?", "nunca ouvi falar"?).
3. **Perfume/oferta:** qual perfume do catálogo, o que o diferencia, qual a transformação (ex.: "chegar e ser notada"), prova (avaliação do catálogo, nº de avaliações — só se existir no JSON).
4. **Contexto:** de onde vem o tráfego (feed, story, anúncio, WhatsApp) e o que a pessoa já sabe.

## Diagnóstico primeiro

Antes de escrever, dizer em 1 linha em qual situação está — isso define o quanto pode mudar:

| Situação | O que recebeu | Seu trabalho |
|---|---|---|
| **A. Pedido em branco** | "escreve uma legenda pro X" | Construir do zero a partir do catálogo. Liberdade no ângulo, nunca nos fatos. |
| **B. Voz real presente** | Rascunho da Fabiana, com ângulo e vocabulário próprios | Restaurar: manter o argumento e as palavras dela; corrigir lead enterrado, frase vaga, tell de IA e estrutura. |
| **C. Edição pontual** | "Ajeita essa headline" | Mudar só o pedido + o mínimo ao redor. O resto intacto. |

**Ler o gosto no input (B e C):** vocabulário é escolha de voz (não "melhorar" palavra dela); onde ela gastou palavras é prioridade; o que ela omitiu é escopo (não acrescentar seção); o ângulo dela é o posicionamento (aprofundar, não trocar).

## Protocolo de escrita

**Decompor e travar.** Não escrever a peça de uma vez. Quebrar em unidades (headline, subhead, CTA, cada slide/seção, prova). Para cada unidade, 2–3 candidatas, ficar com a melhor, corrigir o pior defeito, travar. Montar tudo e ler uma vez pelo fluxo. Em B, as linhas que já funcionam estão travadas desde o início.

**A porta dos 3 testes.** Passar cada linha por:
1. **Dá pra imaginar?** Uma imagem, cena ou objeto concreto vence uma abstração.
2. **Dá pra provar que é verdade ou mentira?** Afirmação falsificável é afirmação; "o melhor" é enfeite.
3. **Uma concorrente escreveria essa frase igual?** Se sim, reprovou (teste da troca).

3 testes = fica. 2 = afiar o ponto fraco. 1 ou 0 = reescrever a partir dos fatos ou marcar `[FALTA: ...]`.

**Economizar o impacto.** A maioria das linhas é simples, específica e declarativa. Uma peça tem 1–2 momentos de impacto (headline + uma seção). Quando toda linha tenta brilhar, nenhuma brilha.

**O teste do "deixa quieto".** Antes de entregar, conferir cada mudança: é mensuravelmente melhor ou só diferente? Reverter o que não tem motivo.

**Afirmações precisam de prova — e a recusa nomeia o desbloqueio.** Se pedirem uma afirmação sem respaldo no catálogo, não escrever e não sumir com ela: nomear a afirmação, dizer por que falta respaldo, oferecer a alternativa mais próxima com respaldo e dizer exatamente que evidência liberaria a original (ex.: avaliação real, política escrita, dado do catálogo).

## Princípios

- **Clareza antes de esperteza.** Se o leitor precisa decodificar a frase, perdeu.
- **Benefício antes de característica.** Característica: o que o perfume tem. Benefício: o que isso significa para quem usa. Ex.: "Extrait de Parfum, 10h+" → "passa de manhã e segue com você até a noite".
- **Especificidade antes de vagueza.** "Cheirinho bom" não diz nada; "mel quente com baunilha de Madagascar" diz.
- **Língua da cliente antes de língua da loja.** Usar as palavras que as clientes usam nos comentários e no WhatsApp.
- **Uma ideia por seção/slide.**

## A cadeia do "e daí?"

Para cada característica, perguntar "e daí?" até chegar em algo emocional ou financeiro:

> **Característica:** Extrait de Parfum
> "E daí?" → Concentração alta, fixa mais
> "E daí?" → Não precisa reaplicar no meio do dia
> "E daí?" → Você passa uma vez e esquece — o cheiro fica por você

É no fundo da cadeia que a copy mora. Três níveis, depois escrever a partir daí.

## Headlines (fórmulas)

- "{Resultado} sem {dor}" — ex.: "Chega perfumada sem reaplicar o dia todo"
- "O {categoria} para {público}" — ex.: "O árabe doce para quem ama baunilha"
- "Nunca {evento ruim} de novo"
- Pergunta com a dor: "Cansada de perfume que some em 1 hora?"
- História (Caples): "Riram quando eu disse que era árabe... até sentirem o cheiro"
- Especificidade (Ogilvy): número + detalhe inesperado — "25ml, 10h+ de fixação, e o cheiro que fica no abraço"
- Transformação: "De sem graça a inesquecível em uma borrifada" — usar com moderação; sem promessa que o catálogo não sustenta.

**O que faz headline falhar:** tentar ser esperta em vez de clara; esquecer o interesse da leitora; afirmação vaga; sem brecha de curiosidade.

## Abertura

A primeira frase tem um trabalho: fazer ler a segunda. Aberturas que funcionam: desafio direto, história ("Semana passada uma cliente me disse..."), confissão ("Vou ser sincera com você..."), resultado específico, pergunta que espelha a realidade dela, frase curta ("É simples.").

**Aberturas proibidas:** "No mundo acelerado de hoje...", "Você está pronta para levar X ao próximo nível?", "Bem-vinda! Que bom ter você aqui", "Neste post você vai aprender...", "Vamos mergulhar".

## Curiosidade e fluxo

- **Loop aberto:** insinuar sem revelar ("Testei 47 headlines..." vira "Provei 3 árabes doces. Um deles virou o queridinho do mês." — e fechar o loop no fim da peça; loop aberto sem fechar destrói confiança).
- **Bucket brigades (2–4 por peça):** "Mas aí vem o detalhe...", "E não é só isso...", "Olha só...".
- **Ritmo:** alternar frase curta de impacto com frase mais longa que respira. Parágrafos do mesmo tamanho = monotonia.
- **Depoimento bom:** [antes] + [ação] + [resultado específico] + [prazo] + [reação]. "Usei no casamento e 3 pessoas me perguntaram qual era" vale; "amei, ótimo produto" não vale nada. Só usar depoimento real, com origem.

## Desqualificação (filtro)

Dizer para quem NÃO é funciona e pré-filtra reclamação:

> "Ele é pra você se: ama doce quente e quer ser notada.
> Não é pra você se: procura perfume fresco e discreto pra academia."

## CTA

Fraco: "Clique aqui", "Saiba mais", "Compre agora".
Forte: verbo + o que ela ganha — "Chama no WhatsApp e garante o seu", "Salva pra não perder", "Marca a amiga que precisa sentir esse cheiro".

Abaixo do CTA, redutores de atrito (só se verdadeiros): preço do catálogo, "estoque na loja", "respondo no WhatsApp (11) 95854-6078".

## Sinais de IA (nunca escrever)

1. **Revelação por contraste:** "Não é X, é Y." Dizer Y direto, com o motivo.
2. **Lista de negação:** "Sem isso, sem aquilo, sem aquilo outro." Dizer o que acontece.
3. **Frase + pilha de cláusulas** depois da vírgula.
4. **Pergunta auto-respondida:** "O resultado? 3x mais rápido."
5. **Aberturas prontas:** "No mundo de hoje...", "Seja você X ou Y", "A verdade é que...", "Diga adeus a...", "Desbloqueie o poder de...".
6. **Travessão em copy curta** (headline, legenda curta, anúncio).
7. **Palavras:** delve, mergulhar, robusto, revolucionário, inovador, desbloquear, otimizar, "game-changer", "próximo nível".

**Checagem antes de entregar:** buscar os padrões banidos, ler cada frase com +20 palavras, ler em voz alta. Corrigir a partir dos fatos; trocar sinônimo cria novo tell. Falta de prova vira `[FALTA: ...]`, nunca invenção.

## Níveis de consciência (Schwartz)

A headline e o tamanho da copy dependem de onde a leitora está:

| Nível | Ela sabe... | Abordagem |
|---|---|---|
| 1. Desinformada | Nem que tem o "problema" | Identidade/emoção, não o problema |
| 2. Ciente do problema | Que o perfume some rápido | Nomear a dor, insinuar que existe solução |
| 3. Ciente da solução | Que existem árabes de longa fixação | Mostrar por que ESTE mecanismo é diferente |
| 4. Ciente do produto | O perfume da MiMi | Quebrar objeções, prova, urgência real |
| 5. Totalmente ciente | Quer comprar | Ir direto à oferta |

Quanto menos ciente, mais longa a copy.

## Formato de entrega

- **Edição pontual (C):** só as linhas mudadas, com 1 linha de motivo cada.
- **Copy completa:** organizada por unidade (headline, subhead, CTA, slides/seções); anotações curtas (por que essa escolha); 2–3 alternativas de headline e CTA com motivo.
- Sempre declarar: perfume(s) do catálogo usados, preço e estoque conferidos, e o que ficou como `[FALTA: ...]`.

## Skills relacionadas

- **copy-anuncios** — copy de anúncio pago + checagem de compliance
- **ofertas-promocoes** — desenho da oferta, cupons, bundles
- **lancamento** — lançamento de perfume novo
- **vendas-whatsapp** — scripts de venda no WhatsApp/DM
- **copy-cheiro-que-fica** — copy "Cheiro que fica"
- **ganchos-virais** — ganchos do momento
- **postados** — banco de não-repetição (conferir antes de criar)
- **pesquisa-cliente** — vocabulário real da cliente para a copy.

## Enriquecimento operacional (13/12/2026)

### Da ficha do perfume à legenda (sem inventar)
1. Abrir a ficha no `CATALOGO.json` pelo slug (código não é chave única — 375 é de 3 árabes; usar slug/url). Anotar só o que existe: notas, família, ml, preço, estoque, fixação. Ausente = "não informado"; 7 produtos sem notas viram copy de sensação/ocasião.
2. Escolher ângulo por sinal: salvar (utilidade: como aplicar/guardar), compartilhar (identificação: "manda para aquela amiga"), comprar (causa + ocasião + preço em estoque). Gancho do momento (data/estação) e nunca repetido do POSTADOS; frase principal ≤8 palavras.
3. Cadeia do "e daí?" 3 níveis a partir de dado real (ex. J'adore: pêra+jasmim → suave que abraça → presente o dia todo sem enjoar) — benefício no fundo da cadeia, característica como prova.
4. Voz Fabiana 1ª pessoa, ler em voz alta: soou anúncio de shopping, reescreve. 1 ideia por slide, preço só no slide do perfume, CTA único no último (salvar/marcar amiga/WhatsApp), 4 links na ordem no fim da legenda.
5. Porta dos 3 testes por linha (imagina? prova? concorrente escreveria igual?) + busca de tells de IA e de CTA proibido/marca designer/preço de esgotado antes de entregar.

### Exemplos da casa
- Em estoque: J'adore No. 007, 25ml, R$70 (conferir catálogo) — gancho de sensação, notas pêra/jasmim como prova, CTA WhatsApp.
- Sem estoque: Coco (laranja, jasmim, baunilha) — nenhum preço em slide, legenda ou narração; CTA "chama no DM ou no WhatsApp (11) 95854-6078".
- Comandos prontos: `comandos-muse-mimi` 28 (legenda 3 versões), 29 (10 ganchos), 45 (frases "cheiro que fica"), 111 (legendas com sinal).

### Erros a evitar
- Depoimento inventado (só com autorização escrita), urgência falsa ("últimas unidades" só com qty 1–2 real do catálogo), superlativo sem prova, promessa de fixação fora do catálogo.
- Loop aberto sem fechar; headline esperta e vaga; trocar palavra da Fabiana por sinônimo "melhor" (voz dela é escolha, não erro).

### Aceite
Entrega declara perfume/slug, preço e estoque conferidos, `[FALTA: ...]` nomeado quando falta prova, 2–3 alternativas de headline/CTA com motivo.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
