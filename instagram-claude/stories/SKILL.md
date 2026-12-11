---
name: instagram-claude-stories
description: Escrever os stories do dia da MiMi — sequência de 3 a 7 frames, 1 ideia por frame, o pedido no frame 4. Use quando for planejar stories.
---

# Stories — instagram-claude/stories

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc`. Fonte: `ig-story` do pacote do Claude, adaptada. **Limites da MiMi:** stories vão pelos crons diários com marcador de aprovação — não agendam (`--publish-at` dá 400 "Meta One Required"). Figurinhas (enquete, pergunta, link, contagem) **não existem na API** — só no app, pelo Elton.

## 1. Stories não são um feed menor

O feed é como estranhos acham a loja. Os stories são como quem já segue decide se vale a pena comprar — e são a única superfície onde 1 toque vira conversa no DM. O trabalho aqui é profundidade, não alcance.

## 2. A forma do dia

3 a 7 frames por dia. Acima de 7, a taxa de toque-para-frente sobe e os últimos frames não chegam a ninguém — que é exatamente onde as pessoas põem o pedido.

```
1      ABERTURA  algo acontecendo hoje, com rosto ou mão (Fabiana
                 ou o frasco sendo usado). Texto sobre fundo liso
                 é passado direto.
2–3    MEIO      o conteúdo de verdade: o processo, o resultado,
                 o erro, o perfume do dia.
4      PEDIDO    1 só: salvar, marcar uma amiga ou WhatsApp.
                 O pedido fica no frame 4, não no 7 — a conclusão
                 cai a cada toque e o pedido tem que ser visto por
                 quem ainda está lá.
5      FECHO     a resposta, o resultado ou a preparação de amanhã.
```

## 3. Regras

- **Rosto ou mão no primeiro frame.** Sem isso, o resto nem é visto.
- **1 ideia por frame.** Ninguém lê parágrafo em story.
- **Texto dentro do meio:** em 1080x1920, nada acima de y=250 nem abaixo de y=1600 (a fileira de perfis fica em cima, a barra de resposta embaixo).
- **Fale com 1 pessoa.** "Você", no singular — story é a coisa mais próxima de uma conversa.
- **Foto real do produto (Regra nº 0);** texto composto no builder, nunca escrito na imagem gerada; metadados MiMi (Regra nº 3).
- **Preço só se em estoque;** sem marca de designer; fundo azul #1A2E5A + 60-30-10.
- **Enquete do dia** (tipo 27): a audiência escolhe o perfume do post seguinte — a enquete em si só existe no app; o story prepara a pergunta.

## 4. O que NÃO fazer

- Pedido no último frame; 2 pedidos no mesmo dia; CTA "comenta X".
- Frame só de texto colorido na abertura.
- Texto fora da zona segura (cortado pela interface).
- Repetir frase, perfume ou tema já postado — conferir `POSTADOS.json`.

Ver também: `tweet` (Tipo 1 = stories tweet 720x1280), `stories-tweet`, `boa-noite-ritual`, `plano-postagem` (horários dos crons de stories: 09:20/11:20/13:20/15:20/17:20/19:20).
