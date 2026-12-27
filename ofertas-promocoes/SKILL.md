---
name: ofertas-promocoes
description: "Desenhar ofertas e promoções da MAISON de MiMi — cupons, bundles, brindes, pré-venda, urgência honesta — adaptado ao Bónus Social e à loja fabiana.eu.org. Use quando pedir oferta, promoção, cupom, desconto, bundle, brinde ou 'por que não está vendendo'. Para o texto da oferta, ver copywriting; para anúncio pago, ver copy-anuncios."
---

# Ofertas e Promoções — MAISON de MiMi

> **Atribuição / licença:** adaptado de `offers` v1.0.6 e `pricing` v2.1.7 de [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, © Corey Haines) e de `discounts`, `promotions` e `pricing` de [checkout-page/ecommerce-skills](https://github.com/checkout-page/ecommerce-skills) (MIT, © 2026 Checkout Page). Ideias reaproveitadas, texto reescrito para a MiMi.

## Regras da MiMi (valem por cima de tudo)

- **Fonte única de dados:** `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json`. Preço e estoque só de lá.
- **Sem estoque = sem preço, sem oferta.** Perfume esgotado não entra em promoção com preço; CTA para DM/WhatsApp (11) 95854-6078.
- **Sem marca de designer**; só o nome do perfume. Árabes liberados: Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf.
- **CTA "comenta X" PROIBIDO (regra 6).**
- **Anti-repetição:** conferir POSTADOS.json — oferta, gancho ou CTA já usado não volta igual.
- **Nunca inventar:** preço riscado só se foi o preço real cobrado antes; escassez só com estoque real; prazo só com data real.

## O Bónus Social (a oferta permanente da MiMi)

É o programa de indicação da loja — **não inventar outro cupom por cima dele sem ordem do dono**:

- **Cupom = o @ da pessoa** no Instagram (ex.: cupom = handle da pessoa).
- **R$1 por amigo indicado** que comprar com o cupom.
- **Desconto máximo de R$10 por compra** (o cupom da cliente abate até R$10 do pedido dela).
- **Derretimento:** quando o saldo atinge R$10, perde R$0,10 por dia após 7 dias.
- **Operação:** API interna da loja — `coupon_credit` / `coupon_balance` (helper `~/workspace/custom-connectors/custom.mimi-loja/bin/mimi_api.py`, conector `custom.mimi-loja`; token só no cofre). Conferir saldo real antes de prometer valor em qualquer peça.

**Regra de ouro do Bónus:** o cupom é da pessoa — a copy sempre diz "seu cupom é o seu @" e explica em 1 frase como funciona. Nunca prometer saldo que não foi conferido.

---

## Filosofia

**A oferta é a coisa, não a página.** Copy melhor sobre oferta fraca converte devagar. Oferta mais forte com copy média converte na hora. A maioria dos pedidos de "copy melhor" é, na verdade, pedido de "oferta melhor".

## A equação do valor

```
 Resultado dos sonhos × Probabilidade percebida de conseguir
 Valor = ─────────────────────────────────────────────────────────────────
 Demora até o resultado × Esforço e sacrifício
```

| Alavanca | O que significa na MiMi | Como mexer |
|---|---|---|
| **Resultado dos sonhos ↑** | O que ela realmente quer (ser notada, se sentir linda, presentear bem) | Nomear o objetivo maior por trás da compra |
| **Probabilidade ↑** | Ela acredita que vai conseguir? | Prova (avaliações reais do catálogo), especificidade, garantia real |
| **Demora ↓** | Quanto tempo até o resultado | Compra fácil no WhatsApp, envio rápido, resposta na hora |
| **Esforço ↓** | O que custa além do dinheiro | Poucas decisões, recomendação única, pagamento simples (Pix) |

**Implicação:** a maioria dos pedidos de "baixar o preço" é pedido de "subir o numerador ou descer o denominador". Preço é a comparação, não o valor.

## Anatomia de uma oferta completa

Uma oferta completa tem 6 componentes. Faltar um deles derruba conversão:

| # | Componente | Pergunta que responde |
|---|---|---|
| 1 | Entregável central | O que ela recebe? (o perfume, ml, notas) |
| 2 | Pilha de bônus | O que mais ela recebe que faz o central parecer barato? |
| 3 | Garantia | E se não funcionar? (só a garantia real da loja) |
| 4 | Escassez / urgência | Por que agora, não depois? (só a real) |
| 5 | Nome | Como essa oferta se chama? |
| 6 | Preço + pagamento | Quanto e como paga? (Pix, catálogo) |

Ofertas fracas falham em bônus (nenhum), garantia (nenhuma ou errada) ou escassez (nenhuma, ou falsa). Ofertas agressivas demais falham em garantia (promessa demais) ou escassez (contador falso).

## Loop de diagnóstico ("não está vendendo")

1. Dizer a oferta atual em linguagem simples: nome, preço, o que recebe, garantia, prazo.
2. Rodar a equação do valor: pontuar cada alavanca de 1–10. A menor é o gargalo.
3. Auditar a anatomia: qual dos 6 componentes falta ou está fraco?
4. Consertar UMA alavanca por iteração. Não reconstruir tudo.
5. Projetar com honestidade: uma mudança de componente dá ~10–40% de melhora relativa. Multiplicar, não somar.

## Quando NÃO usar tática de oferta

- **Escassez manipulada** — contador falso, "só 3 unidades" mentiroso. Ganho curto, confiança destruída. Não.
- **Garantia exagerada** — prometer o que a loja não cobre. Não.
- **Inflação de bônus** — empilhar "R$500 em bônus" num perfume de R$70. Cliente esperta percebe.
- **Desconto para conquistar** — quem compra só pelo desconto some no mês seguinte e ancora o perfume como barato. Desconto é para recompensar quem já é cliente ou para janela real (lançamento, data). Subir o valor com a oferta, em vez de baixar o preço.

## Descontos: como dimensionar e escrever (regras adaptadas ao real)

1. **Preço de referência tem que ser real.** Preço riscado ("de R$ X por R$ Y") só se X foi o preço cobrado de verdade antes. Sem isso, não há desconto para enquadrar.
2. **Calcular os 3 números:** desconto D = preço cheio − preço de oferta; % off = D / cheio; "era X% mais caro" = D / oferta. Ex.: cheio R$90, oferta R$60 → D=R$30, 33% off, "era 50% mais caro".
3. **Profundidade:** desconto acima de 40% soa como sinal de baixa qualidade e, acima de 60%, tende a reduzir vendas — principalmente para marca pouco conhecida ou produto que não dá para avaliar antes de comprar. Propor teto de 40% e trocar o resto por brinde ou bundle. Exceção: liquidação explícita, declarada como motivo.
4. **Valor ou %?** Preço cheio **≥ R$100 → mostrar o valor** ("R$120 off" — em reais, "R$ 30 de desconto"). Preço cheio **< R$100 → mostrar a %** (o número da % é maior que o do valor). Perfume MiMi é quase sempre < R$100 → % off, de preferência como "era X% mais caro".
5. **Manter a terminação do preço:** preço de oferta termina como o preço cheio (R$79 → R$59, não R$59,99). Sempre mostrar o preço cheio ao lado do de oferta.
6. **Cupons:** loja toda (ou quase) → **% off** ("15% off em tudo"); produto/marca específico → **valor em R$** ("R$10 off no X"). Cupom que acumula sobre item já marcado: aplicar o desconto combinado.
7. **Condição antes da recompensa:** "Gaste R$100 e ganhe R$10 off", não "Ganhe R$10 off quando gastar R$100". Soa recompensa, não restrição.
8. **Prazo, se houver:** curto (24–48h), com motivo declarado (aniversário da loja, data real) e fuso/horário. Prazo online gera mais visita que venda imediata — não depender só dele. **Nunca limitar por quantidade** ("só 500 unidades"): quem perde fica com raiva e troca de marca.

## Promoções que não são corte de preço

Perfume é **hedônico** (comprado por prazer, experiência, cheiro) — e produto hedônico responde melhor a brinde e bundle do que a desconto seco.

| Mecânica | Regra adaptada à MiMi |
|---|---|
| **Pré-venda (lançamento a 3+ semanas)** | Brinde, não desconto. Brinde vence desconto por larga margem quando falta muito para o lançamento. Lançamento a ~1 semana: brinde ou desconto, tanto faz. |
| **Bundle** | O produto desejado é o brinde: "Leve o X, ganhe o Y por R$0" — enquadrar o produto procurado como brinde, só entre itens de valor comparável. |
| **Enquadrar como brinde, não como preço especial** | "Leve X, ganhe Y por R$0" em vez de "X + Y por preço especial". O enquadramento de brinde reduz devoluções. |
| **"Grátis"** | Escrever **"por R$0"** no lugar de "grátis": o numeral lembra o dinheiro não gasto; "grátis" soa como coisa sem valor. |
| **Upgrade** | Cobrar valor simbólico (R$0,10 / R$1) em vez de dar de graça: o preço minúsculo dá referência de comparação e o upgrade parece negócio melhor. |
| **Ocasião inventada** | Amarrar a promoção a uma data criativa e relevante (aniversário da loja, Dia do Perfume, chegada do verão) — "Promoção de Aniversário" genérica não conta. |
| **Urgência** | Prazo curto e justificado com data/hora. Nunca teto de unidades. |
| **Esgotado visível** | Manter 10–30% das variantes como "esgotado" visível (sinal de procura); acima de 30%, esconder algumas ou repor. |
| **Recompensa variável** | "10% ou 30% off na próxima" supera recompensa fixa em recompra. |

## Preço cheio: dígitos e posicionamento

- **Padrão MiMi: preço redondo** (R$70, R$79, R$80). Perfume premium/hedônico decide por sentimento e qualidade — redondo sinaliza qualidade; R$69,99 sinaliza pechincha e derruba a imagem premium. Usar "just-below" (R$69,99) só em promoção ou categoria focada em preço, e só quando o dígito da esquerda realmente cai.
- **Preço preciso** (R$73,50) só quando precisa sinalizar cálculo/negociação — não é o caso da loja.
- **Posição:** preço abaixo da foto do produto na página (o mesmo preço parece menor). Nunca acima.
- **Componentes/add-ons:** valores redondos, mesma terminação, sem taxa de serviço solta.
- **Nunca:** preço riscado falso, preço de esgotado, "preço sob consulta" como tática.

## Formato de entrega

| Item | Valor |
|---|---|
| Mecânica | Ex.: pré-venda com brinde / bundle / Bónus Social |
| Oferta (nome + componentes 1–6) | ... |
| Preço cheio / preço de oferta / exibição | ~~R$90~~ **R$60** — era 50% mais caro |
| Cupom (se houver) | Código, tipo (% ou R$), regra de acúmulo |
| Prazo | Data/hora real + motivo, ou "sem prazo" |
| Por quê | 1 linha por escolha, citando a regra |
| Evitar | O que foi descartado e por quê |
| Teste | O que testar contra o controle (brinde vs desconto, % vs R$) |

## Skills relacionadas

- **copywriting** — o texto que apresenta a oferta
- **copy-anuncios** — a oferta no anúncio pago
- **lancamento** — pré-venda e lançamento
- **vendas-whatsapp** — fechar a oferta na conversa
- **catalogo-perfumes** — preços e estoque (fonte única)
- **cartao-pix** — pagamento via Pix

## Enriquecimento operacional (13/12/2026)

**Procedimento (desenhar qualquer oferta):**
1. Confirmar no `CATALOGO.json`: perfume em estoque, preço cheio real, qtd. Esgotado não entra em oferta com preço. Conferir POSTADOS (oferta/gancho/CTA não repete).
2. Diagnosticar antes de mexer: equação do valor + anatomia de 6 componentes; consertar UMA alavanca por iteração.
3. Escolher a mecânica pela distância: lançamento a 3+ semanas = brinde; ~1 semana = brinde ou desconto; hedônico responde melhor a brinde/bundle que a corte seco. Comandos 80 (oferta da semana), 90 (kit), 95 (relâmpago com data/hora e morte do prazo, sem prorrogação).
4. Bónus Social é a oferta permanente e o único desconto: cupom = @ (sem @, maiúsculo), R$1 por amiga confirmada que também segue, máx. R$10/compra, derretimento R$0,10/dia após 7 dias ao atingir R$10; saldo só via `coupon_balance`, sempre com o link fabiana.eu.org/conta (comando 81). Não criar cupom novo por cima sem ordem do dono.
5. Entregar no formato da tabela final, com o teste contra o controle (dono do teste: `testes-ab-criativos`).

**Exemplo da casa:** kit presente com 2 em estoque — Classique Femme R$75/25ml (qtd 2) + Invictus Victory Victorioso R$70/25ml (qtd 3), total R$145 sem desconto inventado (conferir catálogo); enquadrar pelo ocasião/presente e somar o Bónus Social como recompensa de indicação, não como corte. "Últimas unidades" (comando 89) só com qtd 1–2 real — ex.: Royal Blend Nero qtd 1 (conferir catálogo), citando o número real.

**Erros registrados a evitar:** preço riscado que nunca foi cobrado; contador/escassez falsa; desconto >40% sem liquidação declarada; prometer saldo de Bónus não conferido; CTA "comenta X" na peça da oferta.

**Aceite/QC:** preço cheio = catálogo do dia, prazo com data/hora/motivo ou "sem prazo", condição antes da recompensa, aprovação do dono antes de anunciar.

## Teste 100 personas — metade/atual/dobro

Antes de baixar preço: criar 100 personas por segmento, cada uma
com motivo pra dizer não, e mostrar a oferta de 3 jeitos — metade,
atual, dobro mudando a oferta só com coisa entregável (2º frasco em
estoque, escolha guiada DM/WhatsApp, Bônus Social). Personas
inventadas: serve para achar objeção e melhorar a oferta, nunca
prever venda; gente real liga mais para preço. Dobro só com soma
real dos componentes ≈ preço; sem amostra/decant prometido se não
for entregável. Preço real não muda por simulação.
Teste Badee 27/12: metade 55 compradores/R$7.425, atual
41/R$11.070, dobro-kit casal 12/R$6.480 — desconto trouxe gente e
tirou receita; objeção nº 1 projeção no trabalho, responde com
ocasião/dose. Relatório em your_files/teste-100-personas-oferta-mimi-27-12.md.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
