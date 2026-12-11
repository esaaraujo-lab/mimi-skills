---
name: instagram-claude-carrossel
description: Montar carrossel do Instagram da MiMi — capa que ganha o deslize, 1 ideia por slide, fechamento que salva. Use quando for transformar uma ideia em carrossel.
---

# Carrossel — instagram-claude/carrossel

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc`. Fonte: `ig-carousel` + `ig-carousel-planner` do pacote do Claude, adaptadas. Na MiMi, o formato concreto de cada tipo vive nas skills de tipo (`carrossel-perfume-v5`, `carrossel-longo-10-slides`, `carrossel-verdade-mentira`, etc.) — esta skill é o método, não o tipo.

## 1. Quando usar carrossel em vez de reel

- **Carrossel:** a ideia tem sequência e precisa ser relida — passos, lista que vale print, antes/depois, comparação. Carrosséis têm a maior permanência do feed (deslizar é interação; rolar, não) e ganham segunda chance: o Instagram pode mostrar de novo a partir de um slide posterior — o slide 2 tem que se sustentar sozinho.
- **Reel:** a ideia tem movimento, rosto ou um desfecho que precisa ser visto acontecendo.
- **Nem um nem outro:** uma afirmação só — vira reel ou tweet, não carrossel.

## 2. Estrutura

6 a 10 slides (o teto é 20; abaixo de 5 o deslize nem começa). Na MiMi, o v5 usa 4 e as séries usam 7–10 — o tipo manda; o método abaixo vale para todos.

```
1      CAPA      o gancho. 6 palavras ou menos, legível na grade em
                 miniatura. 1 linha de promessa embaixo.
2      O MOTIVO  por que isso importa, em 1 frase. É uma segunda
                 capa — não pode ser preparação.
3 a N  1 IDEIA POR SLIDE. Título de 3 a 7 palavras, no máximo
                 25 palavras embaixo. Se precisa de parágrafo, são
                 2 slides.
N+1    RESUMO    tudo como lista. É o slide do print — tem que se
                 sustentar sem contexto.
ÚLTIMO CTA       1 ação só: salvar, marcar uma amiga OU WhatsApp.
                 Nunca "comenta X" (regra 6).
```

## 3. Regras de slide

- **A capa é 80% do resultado.** Se ninguém desliza, nada mais importa.
- **Desenhe para o corte da grade:** 1080x1350, texto bem dentro do meio, livre dos 120 px externos de cada lado.
- **Numere os slides** (3/8) — ver o fim aumenta a conclusão.
- **Nenhum slide é parágrafo.** Não coube em 25 palavras, divide.
- **@maison.demimi em todo slide**, pequeno, no canto inferior — prints viajam sem você.
- **Texto alternativo na capa, no mínimo.**
- **Foto real do produto (Regra nº 0); nunca escrever texto na imagem gerada** — o texto do slide é composto no builder (Pillow), não na geração.
- **Preço só no slide do perfume e só se em estoque;** sem marca de designer; fundo azul #1A2E5A + 60-30-10 (paleta do `sistema-cores-60-30-10`).

## 4. O que NÃO fazer

- Legenda cortada em pedaços virando slides (cada slide é 1 ideia, não 1 trecho).
- Capa com mais de 6 palavras ou promessa que o carrossel não entrega.
- Dois pedidos no fechamento; CTA de comentário com palavra-chave.
- Repetir gancho, texto ou CTA já postado — conferir `POSTADOS.json` antes.

Ver também: `carrossel-perfume-v5`, `carrossel-5-formatos`, `carrossel-fura-bolha`, `ganchos-virais`, `legendas-instagram`.
