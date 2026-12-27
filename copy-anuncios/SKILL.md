---
name: copy-anuncios
description: "Escrever copy de anúncio Meta/Instagram da MAISON de MiMi — texto principal, headline, descrição e roteiro UGC — e checar antes de veicular. Use quando pedir anúncio, ad, criativo pago, hook de anúncio ou 'isso passa na Meta?'. Inclui a checagem de palavras-gatilho proibidas e das regras da MiMi."
---

# Copy de Anúncios — MAISON de MiMi

> **Atribuição / licença:** adaptado de `ad-copy` e `compliance-checker` de [robpalmer99/claude-code-copywriting-skills](https://github.com/robpalmer99/claude-code-copywriting-skills) (CC-BY-4.0, Rob Palmer). Ideias reaproveitadas, texto reescrito para a MiMi.

## Regras da MiMi (valem por cima de tudo)

- **Fonte única de dados:** `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json`. Preço, ml, notas, família e estoque só de lá. Ausente = "não informado".
- **Sem marca de designer**; só o nome do perfume. Árabes liberados: Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf.
- **Sem estoque = sem preço** no anúncio. Esgotado não anuncia com preço; CTA vai para DM/WhatsApp (11) 95854-6078.
- **CTA "comenta X" PROIBIDO (regra 6).** No anúncio: "chama no WhatsApp", "salva", "marca uma amiga", "toca em Saiba mais".
- **Anti-repetição:** conferir POSTADOS.json — gancho, texto ou CTA já usado não volta.
- **Voz da Fabiana, 1ª pessoa**, nos UGCs e vídeos. Anúncio estático pode ser em voz da loja, mas nunca genérico.
- **Nada de urgência falsa:** sem "só hoje" sem data real, sem "últimas unidades" sem estoque real, sem contador falso.

## O trabalho do anúncio

O único trabalho do anúncio é **gerar o clique**. Não fechar a venda, não educar tudo. O clique leva para a loja (fabiana.eu.org), o WhatsApp ou o DM — e é lá que a venda acontece.

---

## Passo 1 — Classificar o briefing

Perguntar se não estiver claro:

### Posição no funil

| Posição | Ela sabe... | Abordagem |
|---|---|---|
| Frio | Nada sobre a MiMi | Problema/curiosidade, copy mais longa |
| Morno | Já viu a MiMi | Mais direto, focado no mecanismo (por que fixa, por que árabe) |
| Retargeting | Visitou a loja | Objeções, prova social, urgência real |

### Nível de consciência (Schwartz)

| Nível | Liderar com | Tamanho | Mandar para |
|---|---|---|---|
| Desinformada | Identidade/emoção | Longo, educativo | Loja / WhatsApp |
| Ciente do problema | Nomear a dor | Médio-longo | Loja |
| Ciente da solução | Diferenciar o mecanismo | Médio | Página do perfume |
| Ciente do produto | Objeções + prova | Curto-médio | Página do perfume |
| Totalmente ciente | A oferta | Curto | Loja / WhatsApp |

Quanto menos ciente, mais longa a copy.

### Estratégia: vender o clique ou vender a solução

- **Vender o clique:** legenda curta, curiosidade, pouca informação. O destino vende. Bom para frio/desinformada e para perfume que precisa de explicação.
- **Vender a solução:** vídeo mais longo, demonstração, prova. O anúncio vende boa parte. Bom para morno+ e perfume visual/simples.
- **Regra:** se o anúncio mostra o perfume, a pessoa vira ciente do produto — não mandar para um conteúdo "cego"; mandar para a página do perfume ou a loja.

### Formato

- **Estático + texto principal** — a legenda faz o trabalho, a imagem para o scroll
- **UGC / talking head curto (15–60s)** — Fabiana falando para a câmera, cara de vídeo de celular
- **Vídeo de história (60–120s)** — arco narrativo pessoal
- **Anúncio de gancho rápido** — vários ganchos em sequência (só para tráfego frio, com roteiro aprovado)

---

## Passo 2 — Escrever o anúncio

### Especificações Meta (referência rápida)

- **Texto principal:** os primeiros 125 caracteres aparecem antes de "Ver mais" — são tudo. O clique em "Ver mais" é uma micro-conversão: tornar a expansão irresistível.
- **Headline:** 27 caracteres ideal no mobile (máx. 40).
- **Descrição:** 27 caracteres visíveis, muitas vezes oculta no mobile — nunca colocar informação crítica aqui. Usar para reduzir atrito ("Respondo no WhatsApp").

### Estrutura do texto principal

```
[Gancho — primeiros 125 caracteres. Loop aberto ou quebra de padrão]
 ← quebra do "Ver mais"
[Expandir: agitar o problema, insinuar o mecanismo, prova]
[CTA: dizer o que fazer]
```

### Estrutura POR QUÊ / O QUÊ / COMO

- **POR QUÊ (problema):** abrir com curiosidade ou gancho contrário; nomear o problema; agitar.
- **O QUÊ (mecanismo):** pivotar para o mecanismo sem revelar tudo. "Existe outro jeito — que foca em ___ em vez de ___."
- **COMO (produto/CTA):** revelar o suficiente para o clique ser inevitável. "Toca em Saiba mais e vê como funciona para você."

### Ganchos

| Tipo | Exemplo MiMi | Quando usar |
|---|---|---|
| Curiosidade | "Tem um motivo para o seu perfume sumir antes do almoço..." | Tráfego frio |
| Contrário | "Tudo que te falaram sobre perfume caro está errado." | Ciente do problema, cética |
| Prova social | "Mais de 100 clientes me perguntam desse árabe toda semana..." (só com número real) | Morno+ |
| História | "Semana passada uma cliente chegou aqui dizendo que nenhum perfume fixava nela..." | Frio, emocional |
| Chamada | "Para quem ama perfume doce e quer ser notada..." | Frio, segmentado |
| Resultado | "Passei de manhã e à noite ainda estavam me perguntando qual era." | Morno/retargeting |
| Quebra de padrão | "Para de rolar. Isso aqui é sobre o seu cheiro." | Frio, mercado saturado |
| Fato curioso | "Esse árabe tem 10h+ de fixação no catálogo — e custa menos que um jantar." (só se for verdade no catálogo) | Desinformada |

**Regras do gancho:** os primeiros 3 segundos / primeira linha têm que parar o scroll; ser específico ("R$ 70, 25ml" em vez de "baratinho"); insinuar sem fechar o loop; dizer o que NÃO é para intensificar o que é ("Não é perfume de shopping...").

### Prova e credibilidade

- Números específicos do catálogo: preço, ml, fixação, nº de avaliações (só os reais).
- Resultado nomeado: "a cliente do casamento" (só história real).
- Nunca: "melhor do mundo", "nº 1", "todo mundo ama" sem base.

### Cadeia do "e daí?"

Para cada característica, perguntar "e daí?" 3 vezes até chegar no emocional. A copy mora no fundo da cadeia (ver `copywriting`).

### UGC / roteiro de vídeo curto (15–60s)

```
[GANCHO 0–3s] Quebra de padrão ou pergunta curiosa
[PROBLEMA 3–10s] Nomear a dor com especificidade
[MECANISMO 10–25s] Insinuar a descoberta, explicar o suficiente
[RESULTADO 25–40s] Transformação específica
[CTA 40–60s] Fechamento natural, como recomendação a uma amiga
```

**Voz:** 1ª pessoa, conversa — "sinceramente", "olha" com moderação; detalhes específicos (nome, data, número); CTA como recomendação, não pitch. **Teste:** uma pessoa real falaria isso em voz alta, no celular? Se soa como redator, reescrever.

### Roteiro de história (60–120s)

Gancho no meio da luta → tentativas frustradas → descoberta → transformação com números e prazo → CTA natural ("só queria contar o que funcionou pra mim, o link tá aqui").

---

## Passo 3 — Entregar variações e testar

Toda entrega de anúncio traz **3–5 variações**, cada uma com seu ângulo (curiosidade, contrário, prova social, história, resultado).

**Hierarquia de testes (por impacto):** 1. ganchos (testar 5–10 com o mesmo corpo) → 2. imagem/thumbnail → 3. tamanho da legenda → 4. duração do vídeo → 5. ângulo da copy.

**Regra de ouro do teste:** um gancho vencedor vira o novo controle e roda por meses; testar ganchos novos sem parar.

---

## Passo 4 — Checagem de compliance (rodar em TODA copy antes de veicular)

### Checklist (PASS / FAIL / WARN)

| # | Categoria | O que verificar |
|---|---|---|
| 1 | Atributos pessoais | Nada de "você" presumindo problema/condição da pessoa ("Você sofre com...?", "mulheres acima de 40 que..."). Usar 3ª pessoa ("Muita gente...") ou 1ª pessoa ("Eu usava..."). |
| 2 | Linguagem sensacionalista/negativa | Nada de "destrói", "mata", "horrível", "pior", "nojento", "ruim", tática de medo, choque. Framing positivo/neutro. |
| 3 | Afirmações de saúde | Perfume NÃO trata, cura, previne nem diagnostica nada. Nada de "terapêutico", "cura", "faz bem pra saúde", "acalma a ansiedade". Fixação e duração só com o dado do catálogo. |
| 4 | Afirmações de dinheiro | Nada de promessa de ganho/renda. "Ganhe dinheiro revendendo" e variações são proibidas no anúncio. |
| 5 | Antes/depois | Nada de antes/depois lado a lado (banido na Meta) nem zoom em parte do corpo. Alternativa: depoimento em vídeo em 1ª pessoa. |
| 6 | Clickbait / loop aberto | Sem loop sem resolução; sem cadeia de cliques escondendo informação; anúncio reflete a página de destino; mesmo domínio (fabiana.eu.org). |
| 7 | Palavras-gatilho | Ver a lista abaixo — toda palavra marcada precisa de substituto. |
| 8 | Página de destino | Produto visível sem assistir vídeo; sem contador falso; sem escassez falsa; política de privacidade/termos acessíveis; preço riscado só se foi o preço real cobrado antes. |
| 9 | Consistência anúncio → página | Mesmo perfume, mesmo preço, mesma mensagem, mesmo domínio. Sem bait-and-switch. |

### Palavras-gatilho proibidas na MiMi

| Proibido | Por quê | Substituto |
|---|---|---|
| "comenta X que eu te mando" (qualquer variação) | Regra 6 da MiMi | "chama no WhatsApp", "salva esse post", "marca uma amiga" |
| Nome de marca designer (Dior, Chanel, etc.) | Regra de marca | Só o nome do perfume |
| "original", "importado original" sem base | Afirmação sem prova | Nome do perfume + dados do catálogo |
| "o melhor perfume do mundo", "nº 1", "imbatível" | Superlativo sem prova | Dado específico do catálogo |
| "100% garantido", "garantia total" sem condições | Promessa sem condição | Dizer a condição real, ou cortar |
| "cura", "terapêutico", "trata", "faz bem pra saúde" | Afirmação de saúde | Cortar; falar de cheiro, fixação, ocasião |
| "só hoje", "últimas unidades", "acaba em X horas" sem base real | Urgência falsa | Prazo real com data e motivo, ou cortar |
| "grátis" para o Bónus Social | O cupom é desconto, não brinde | "R$1 por amigo indicado, até R$10 por compra" (ver ofertas-promocoes) |
| Preço de perfume esgotado | Sem estoque = sem preço | Sem preço; CTA para DM/WhatsApp |
| "você sofre com...", "seu problema é..." | Atributo pessoal (Meta) | "Muita gente me diz que...", "Eu também passava por isso..." |
| "revolucionário", "game-changer", "desbloqueie", "próximo nível" | Tell de IA / clichê | O fato específico |

### Pontuação

Começa em 10. Menos 2 por problema ALTO, 1 por MÉDIO, 0,5 por BAIXO. Piso 0.

| Nota | Classificação | Ação |
|---|---|---|
| 8–10 | Pronto para veicular | Ajustes mínimos |
| 5–7 | Precisa de correção | Corrigir antes de enviar |
| 0–4 | Reescrita grande | Reescrever |

### Formato da checagem

```
## Classificação
- Tipo: anúncio / página / roteiro de vídeo
- Plataforma: Meta (Instagram/Facebook)
- Produto: perfume (físico, e-commerce)

## Checklist
| # | Categoria | Status | Nota |

## Problemas (por severidade)
### Problema 1 [ALTO]
> "trecho exato"
**Regra:** por que viola
**Reescrita:** alternativa pronta para usar

## Nota: X/10 — [Pronto / Precisa de correção / Reescrita]
## Resumo: X altos, Y médios, Z baixos — prioridade de correção
```

**Filosofia:** escrever para converter, depois editar para compliance. Compliance é restrição criativa — sem hype, a copy precisa de história melhor, mecanismo mais forte e prova mais crível.

## Skills relacionadas

- **copywriting** — copy geral, headlines, CTAs
- **ofertas-promocoes** — desenho da oferta anunciada
- **vendas-whatsapp** — onde o clique do anúncio vira conversa
- **copy-cheiro-que-fica** — copy "Cheiro que fica"

## Enriquecimento operacional (13/12/2026)

### Brief mínimo antes de escrever (se faltar, declarar a suposição)
Perfume em estoque (slug, preço/ml do catálogo), destino do clique (página do perfume, loja ou WhatsApp), temperatura (frio/morno/retargeting), formato (estático, UGC 15–60s, história 60–120s) e prova real disponível (avaliação do catálogo, depoimento autorizado — sem prova, sem número).

### Montagem executável
1. Primeiros 125 caracteres = gancho completo (loop aberto ou quebra de padrão) antes do "Ver mais"; headline ≤27 caracteres ideal; descrição só redutor de atrito ("Respondo no WhatsApp"), nunca dado crítico.
2. Corpo POR QUÊ/O QUÊ/COMO vendendo o clique: mecanismo insinuado, destino vende. Anúncio que mostra o perfume manda para a página dele/loja, nunca para conteúdo cego.
3. 3–5 variações por ângulo (curiosidade, contrário, prova, história, resultado); teste nesta ordem: gancho → imagem/thumbnail → tamanho da legenda → duração → ângulo. Um vencedor vira controle; não trocar tudo de uma vez.
4. UGC na voz da Fabiana, cara de celular: gancho 0–3s, dor 3–10s, mecanismo 10–25s, resultado 25–40s, CTA recomendação 40–60s. Ler em voz alta: soou redator, reescreve.
5. Compliance PASS/FAIL/WARN nas 9 categorias + palavras-gatilho antes de veicular; nota e reescrita pronta por problema ALTO. Consistência anúncio→página: mesmo perfume, preço e mensagem.

### Exemplo
Qaed Al Fursan (R$260, 90ml — conferir catálogo): gancho de resultado/prova para morno, destino página do perfume, CTA WhatsApp. Esgotado não anuncia com preço; Bónus Social se explica como R$1 por amigo até R$10, nunca "grátis" (comando 81).

### Erros a evitar
- Atributo pessoal ("você sofre com..."), antes/depois lado a lado, saúde/terapêutico, urgência sem data/estoque real, marca designer, "comenta X", preço riscado que nunca foi cobrado.
- Prometer segmentação/resultado sem dado; veicular sem aprovação do dono.

### Aceite
Variações entregues com ângulo nomeado, compliance rodado com nota, destino e preço conferidos no catálogo. Comando 88 gera as 3 variações; esta skill é o critério.

## Nome dinâmico no anúncio (27/12/2026)

A plataforma de anúncios permite inserir variável de nome na copy
(primeiro nome, sobrenome ou nome completo de quem vê), pelo botão
de inserir na caixa de texto. Cada pessoa vê o próprio nome no
anúncio — efeito "estão falando comigo", que soma à conexão da
dor/contexto já trabalhada na peça.

Regras MiMi:
1. Variável, nunca nome digitado: escrever `{primeiro_nome}` no
   rascunho e inserir a variável da plataforma ao montar. Primeiro
   nome é o padrão; nome completo só em retargeting quente.
2. Nome entra no gancho (primeiros 125 caracteres), uma vez só.
   Repetir o nome vira bajulação e reprova no QC de copy.
3. Sempre rodar controle sem nome, mesma peça: nome é hipótese de
   clique, mede-se contra o controle, não se assume ganho.
4. Compliance continua valendo: nome não autoriza atributo pessoal
   ("{primeiro_nome}, você sofre com..."), urgência falsa nem
   promessa. Dor genérica da ocasião, sim; diagnóstico da pessoa, não.
5. Fallback legível: se a variável não preencher, a frase precisa
   continuar fazendo sentido sem o nome.
6. Veicular só com aprovação do dono, estoque reconferido e
   destino consistente anúncio→página.

Teste da casa 27/12: 3 variações I Love J'adore 25ml foto real —
controle sem nome, nome+benefício, nome+dor — em
`qc/gerados/anuncio-nome-dinamico-27-12/`, QC aprovado, não
veiculado. Hooks G260–G262 em `ganchos-virais`, NÃO TESTADOS.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
