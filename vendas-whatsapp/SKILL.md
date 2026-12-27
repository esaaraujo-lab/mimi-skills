---
name: vendas-whatsapp
description: "Vender por WhatsApp e DM da MAISON de MiMi — da primeira resposta ao fechamento, com objeções, follow-up e FAQ. Use quando pedir script de venda, resposta de DM, como responder cliente no WhatsApp, objeção ('tá caro', 'vou pensar') ou follow-up. WhatsApp da loja: (11) 95854-6078. Sem 'comenta X'."
---

# Vendas por WhatsApp / DM — MAISON de MiMi

> **Atribuição / licença:** adaptado de `conversational-sales` de [aronhy/marketing-skill-hub](https://github.com/aronhy/marketing-skill-hub) (conteúdo Markdown sob CC BY-NC 4.0, © 2026 Aron Houyu; scripts sob MIT). Ideias reaproveitadas, texto reescrito para a MiMi. **Nota:** a licença original do conteúdo é CC BY-NC 4.0 (uso não-comercial) — esta adaptação é de uso interno da loja, sem redistribuição.

## Regras da MiMi (valem por cima de tudo)

- **WhatsApp da loja: (11) 95854-6078.** Instagram DM é o outro canal. Só responder quem chamou ou optou por receber.
- **Fonte única de dados:** `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json`. Preço, ml, notas, família e estoque só de lá. Ausente = "não informado". **Nunca inventar** preço, estoque, prazo de entrega ou política.
- **Sem estoque = sem preço.** Esgotado: não informar preço; oferecer entrar na lista de espera e chamar quando voltar.
- **Sem marca de designer**; só o nome do perfume. Árabes liberados: Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf.
- **CTA "comenta X" PROIBIDO (regra 6)** — não existe "comenta" no WhatsApp; o CTA aqui é a própria conversa.
- **Voz da Fabiana, 1ª pessoa**, como Moça dos Perfumes. Mensagens curtas, 1–3 linhas, uma pergunta por vez.
- **Nada de pressão falsa:** sem "só hoje" sem data real, sem "últimas unidades" sem estoque real, sem avaliação inventada.
- **Não pedir pagamento fora dos canais normais da loja** (Pix / loja fabiana.eu.org). Nunca pedir dado de cartão no chat.
- **Reembolso, reclamação, cotação personalizada e tudo fora do FAQ → passar para humano (Fabiana/o dono).** O roteiro não inventa política.

## Antes de responder

Ler o contexto da loja antes de perguntar (e só perguntar o que falta): produto, preço, estoque, prazo de entrega real, formas de pagamento, principais objeções. Se `.agents/product-context.md` não existir, ao fim da resposta oferecer 1 linha para salvar os fatos da loja lá.

**Contexto da MiMi:** loja de perfumes árabes e importados; venda pelo Instagram (@maison.demimi), loja fabiana.eu.org e WhatsApp; Bónus Social (cupom = @ da pessoa, R$1 por amigo, desconto máx. R$10 por compra — ver `ofertas-promocoes`); quem responde é a Fabiana (ou a equipe em nome dela, na voz dela).

## Regras de ouro da conversa

- **Velocidade ganha:** responder em minutos no horário comercial; fora dele, resposta automática imediata (ver abaixo).
- **Qualificar antes de vender:** 2–3 perguntas, depois recomendar **uma** opção — nunca cinco.
- **Espelhar a língua dela:** mensagem curta, 1 pergunta por vez, sem parede de texto, sem "Prezada Senhora".
- **Responder a pergunta feita primeiro**, depois acrescentar 1 detalhe útil.
- **Terminar a maioria das mensagens com uma pergunta simples ou um próximo passo claro.**
- **Toda cliente repetida vira FAQ; toda objeção repetida vira ângulo de anúncio** (mandar para `copy-anuncios`).
- **Registrar a conversa no mesmo dia** (nome, perfume de interesse, origem, estágio, próximo passo) — nenhuma cliente vive só dentro do aplicativo de chat.

## Fluxo de venda (B2C — perfume)

**1. Abertura (depois da primeira mensagem dela)**
> Oi, [nome]! Obrigada por chamar 😊 Me conta: é pra você ou é presente?

**2. Descoberta (2–3 perguntas, uma por mensagem)**
> E o que você procura — um doce, um fresco, ou um marcante pra noite?
> Alguma nota que você ama ou que não pode faltar? (baunilha, oud, flor...)

**3. Recomendação (uma opção só)**
> Então o [nome do perfume — só do catálogo] é a sua cara: [1 nota principal + 1 benefício real, ex. fixação do catálogo]. Quer o link da loja?
> (Se esgotado: não informar preço; oferecer lista de espera.)

**4. Prova (se ela hesitar)**
> Entendo super. Olha o que uma cliente me disse dele esses dias: [depoimento real, com origem]. E qualquer coisa estou aqui no WhatsApp pra te ajudar a escolher.

**5. Fechamento**
> Aqui está o link: [fabiana.eu.org/perfume/slug]. Paga no Pix ou no cartão pela loja. Quer que eu já deixe separado pra você?

**6. Follow-up (sem resposta em 24–48h)**
> Oi, [nome], só passando pra saber: ficou alguma dúvida sobre o [perfume] ou o envio?

**7. Último follow-up (depois de 4–5 dias)**
> Sem pressão nenhuma! Deixo aqui. Se bater aquela vontade, é só me chamar 🙂

**8. Pós-compra**
> Seu pedido já está a caminho 🎉 Dica: borrifa nos pontos quentes (pescoço e pulsos) que ele rende mais. Depois me conta o que achou!

**9. Avaliação / indicação (depois de ~14 dias)**
> Oi, [nome]! Como está o [perfume] por aí? Se estiver amando, uma avaliação rapidinha ajuda muito a nossa lojinha: [link]. E lembra: seu cupom é o seu @ — cada amiga que comprar com ele te dá R$1 de desconto, até R$10 por compra!

## Resposta automática (fora do horário)

> Oi! Obrigada por chamar a Maison de MiMi 😊 Estamos offline agora e respondemos [horário]. Enquanto isso, a loja está aberta: fabiana.eu.org — e o catálogo com todos os perfumes está lá. Já volto pra te ajudar!

## Qualificação e pontuação (0–10)

Pontuar cada conversa em 4 fatores para decidir quem recebe atenção primeiro:

| Fator | 0 | 1 | 2–3 |
|---|---|---|---|
| **Encaixe** | Não é o público / não pode usar | Encaixa em parte | Encaixe claro (ocasião, gosto, presente) |
| **Necessidade** | Só olhando | Interesse geral | Problema específico (presente com data, perfume acabou, ocasião) |
| **Orçamento** | Muito abaixo do preço | Perto | Dentro do preço do catálogo |
| **Prazo** | Sem prazo | Em até 3 meses | Em até 1 mês / urgente |

| Nota | Temperatura | Ação |
|---|---|---|
| 8–10 | Quente | Responder pessoalmente agora; enviar link ou fechar hoje |
| 5–7 | Morna | Resposta pessoal em horas; enviar prova ou FAQ; follow-up em 2–3 dias |
| 0–4 | Fria | Resposta educada e útil, sem perseguir |

**Sinais de compra:** pergunta prazo de entrega, formas de pagamento, se tem em estoque, política de troca; menciona data ou evento.
**Sinais de alerta:** só pede o menor preço sem contexto; pede amostra grátis grande sem se identificar; pede pagamento em conta estranha ou oferece pagar a mais com estorno (golpe comum); recusa dar qualquer dado.

**Tempo de resposta:** quente < 15 min no horário comercial; morna < 2h; fria < 1 dia útil.

## Objeções

| Objeção | Resposta |
|---|---|
| "Tá caro." | "Entendo! Ele é Extrait de Parfum, então rende muito — [fixação do catálogo]. E o seu cupom (@[dela]) abate até R$10 se você indicar amigas. Quer que eu te mostre uma opção mais em conta também?" |
| "Vou pensar." | "Claro! Tem alguma coisa específica que ficou em dúvida? Respondo agora pra você decidir com tudo na mão." |
| "É original? Nunca ouvi falar." | "Pergunta justa! A gente trabalha com [marca árabe do catálogo — ex. Lattafa], marca árabe conhecida lá fora. Dá uma olhada nas avaliações na loja: [link]. E você paga pela loja, com toda a segurança." (só listar proteções reais) |
| "O frete demora?" | "Te passo o prazo certinho conforme o seu CEP — me diz o CEP que eu consulto agora?" (nunca inventar prazo) |
| "Tem desconto?" | "O nosso desconto é o Bónus Social: seu cupom é o seu @, cada amiga que comprar com ele te dá R$1, até R$10 por compra. Fora isso, o preço é o mesmo pra todo mundo — [preço do catálogo, só se em estoque]." |
| "Não tem o que eu quero em estoque." | "Ele está esgotado agora, e por isso não te passo preço. Quer que eu te avise no WhatsApp assim que voltar? Te coloco na lista de espera." |
| "Posso pagar como?" | "Pix ou cartão, direto pela loja: [link]. Eu nunca peço dado de cartão aqui no chat, tá?" |

## Reclamações

1. Reconhecer e pedir desculpa pela experiência ("Sinto muito por isso, [nome].").
2. Pedir o que precisa em 1 mensagem (nº do pedido, foto).
3. Oferecer uma solução clara e um prazo.
4. Confirmar que resolveu e agradecer.
Conversa quente vai para e-mail ou ligação se precisar; nunca discutir em comentário público.

## O que nunca dizer

- "Prezada Senhora", "Por gentileza, se digne", "Por que você não responde?"
- Pressão: "Só hoje!" (a menos que seja verdade), "Última chance!!!"
- Afirmação sem base: "melhor do mundo", "cura", resultado que não existe no catálogo.
- Pedir pagamento fora dos canais normais da loja.

## FAQ da MiMi (responder só com o verificado)

Manter 1 resposta curta por pergunta (1–3 frases) + versão curta para o chat. Revisar mensalmente; cada pergunta nova entra na tabela.

| Categoria | Pergunta | Resposta (só o verificado) |
|---|---|---|
| Estoque | Tem em estoque? | Conferir `em_estoque_objeto` no CATALOGO.json antes de responder. |
| Preço | Quanto custa? | Preço do catálogo — só se em estoque. Esgotado = sem preço. |
| Entrega | Quanto tempo demora? / Quanto é o frete? | Consultar o prazo/frete real para o CEP dela; nunca estimar de cabeça. |
| Pagamento | Como pago? | Pix ou cartão pela loja fabiana.eu.org. |
| Bónus Social | Como funciona o cupom? | Seu cupom é o seu @; R$1 por amiga que comprar, até R$10 por compra. |
| Troca/devolução | E se eu não gostar? | Só a política real da loja — se não houver, dizer que vai confirmar com a Fabiana e voltar. |
| Produto | Quantos ml? / Quais notas? | Dados do catálogo (tamanho_ml, notas_topo/coração/fundo). |
| Contato | Como falo com vocês? | WhatsApp (11) 95854-6078, Instagram @maison.demimi, loja fabiana.eu.org. |

**Regra do FAQ:** se a resposta não está verificada, não inventar — dizer "vou confirmar e já te respondo" e confirmar de verdade.

## Checagem semanal do funil

- Novas conversas por origem e temperatura
- Tempo mediano de primeira resposta
- Conversão por estágio (contato → qualificada → oferta enviada → venda)
- Top 3 motivos de perda
- Origens que trazem conversas quentes → avisar o lado dos anúncios (`copy-anuncios`)

## Descartado da fonte (e por quê)

- **Fluxo B2B (MOQ 300, cotação, amostra, proforma)** — a MiMi vende varejo a cliente final; não há pedido mínimo nem venda por atacado.
- **Envio da China / armazém nos EUA / FOB / DDP** — logística da fonte, não da loja.
- **Formulário de captação e planilha de CRM com 20 colunas** — simplificado para registro mínimo da conversa (nome, perfume, origem, estágio, próximo passo); a MiMi não usa formulário.
- **E-mails frios e feiras/trade shows** — fora dos canais da loja.

## Skills relacionadas

- **ofertas-promocoes** — Bónus Social, cupons, bundles (o que oferecer na conversa)
- **copywriting** — tom e texto da Fabiana
- **copy-anuncios** — de onde vêm as conversas (anúncios)
- **lancamento** — lista de espera e pré-venda no WhatsApp
- **catalogo-perfumes** — preços e estoque (fonte única)

## Enriquecimento operacional (13/12/2026)

**Procedimento (cada conversa):**
1. Antes de responder: abrir o slug no `CATALOGO.json` e anotar preço/ml/notas/estoque — responder de memória é o erro nº 1. Esgotado = sem preço + lista de espera.
2. Triagem pelos comandos 76–78: separar dúvida/preço/parceria; parceria nunca leva resposta pronta (avisar o dono); retomada no máximo 1/semana por pessoa, com aprovação.
3. Qualificar (2–3 perguntas, 1 por mensagem) → recomendar UMA opção → link da loja → pergunta de fechamento. Pontuar 0–10 para priorizar (§ Qualificação).
4. Objeção: usar a tabela + comando 79 (3 respostas: pergunta/valor/próximo passo) e escolher 1; "tá caro" nunca vira desconto avulso — Bónus Social é a mecânica (dona: `ofertas-promocoes`, comando 81).
5. Follow-up 24–48h e último em 4–5 dias; depois parar. Registrar nome/perfume/origem/estágio/próximo passo no mesmo dia; dúvida repetida vira FAQ, objeção repetida vira ângulo (`copy-anuncios`).

**Exemplo da casa:** cliente pede "um marcante pra noite": perguntar ocasião/gosto, recomendar Qaed Al Fursan R$260/90ml (açafrão, abacaxi, oud; fixação 6–8h — conferir catálogo) com link do slug; se ela preferir testar antes, alternativa de entrada J'adore R$70/25ml (conferir catálogo) — duas opções, nunca cinco. Pós-compra e pedido de avaliação: comandos 86/94, só com lista real do dono.

**Erros registrados a evitar:** inventar prazo/frete/política de troca; prometer saldo de Bónus sem conferir (`coupon_balance`); depoimento sem origem na etapa de prova; insistir após o segundo "não"; pedir dado de cartão no chat.

**Aceite/QC:** toda afirmação de preço/estoque/fixação rastreável ao catálogo do dia; mensagem 1–3 linhas na voz da Fabiana; nenhum "comenta X"; reclamação/reembolso/fora-do-FAQ → humano.

## Follow-up da pele

Referência: reel, parte 1 da série de abrir uma
perfumaria. O que entra adaptado, sem copiar texto:

- Perfume não se decide na hora do teste: o cheiro de verdade
 aparece na pele horas depois. Quem testou e não levou é
 conversa aberta, não conversa perdida.
- Ficha mínima da cliente no ato: nome, perfume testado,
 gosto declarado e dia do teste. Sem ficha não há follow-up
 nomeado, só chute.
- Retomada nomeada 2–3 dias depois, na voz da Fabiana,
 perguntando como o perfume ficou na pele no fim do dia e
 oferecendo separar um se ela gostou, com preço/estoque
 conferidos no catálogo no dia da mensagem. Uma retomada,
 sem insistir após o segundo "não" (regras acima).
- Memória fora da cabeça da cliente: nome do perfume, preço
 e WhatsApp sempre escritos junto da peça/conversa, nunca
 depender de ela lembrar.
- Amostra de 2ml da fonte NÃO entra como operação: a MiMi
 não vende decant e amostra grátis é decisão do dono,
 registrada aqui como proposta pendente, nunca prometida à
 cliente sem a palavra dele.

## Trocas de frase no pós-venda

Referência: carrossel, 8 slides caderno manuscrito
"não fale / fale". Método adaptado à MiMi, sem copiar texto:

- Pergunta de uso, não de problema: em vez de conferir se
 "deu certo", perguntar se já usou e como ficou na pele —
 abre conversa e alimenta o follow-up da pele acima.
- Reativação nomeada e afetuosa, nunca cobrança de sumiço:
 nome da cliente + saudade da conversa, sem culpa.
- Indicação guiada: em vez de pedir "alguém", perguntar quem
 mais gostaria daquele cheiro — conecta com o Bônus Social
 real da loja, sem inventar condição especial.
- Próximo contato com data combinada, nunca "depois eu chamo":
 dia certo registrado na ficha da cliente.
- Suporte pelo uso, não pelo defeito: dúvida de aplicação,
 fixação ou ocasião chama aqui; problema/reclamação vai
 para humano pelas regras acima.
- Cliente que volta é reconhecida pelo nome e pelo gosto
 registrado, não por desconto inventado: preço e estoque
 sempre do catálogo do dia.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
