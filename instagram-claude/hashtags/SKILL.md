---
name: instagram-claude-hashtags
description: Escolher as 3–5 hashtags de um post da MiMi por tamanho (nicho/média/ampla) para rankear de verdade, sem bloco de 30 tags. Use quando for fechar a legenda de um feed, carrossel ou reel. Não escreve a legenda (use legenda).
---

# Hashtags — instagram-claude/hashtags

> Fonte: `ig-hashtag-strategist` de sergebulaev/instagram-skills (MIT, 1.007 estrelas), adaptada à MiMi.

## Regras da MiMi (valem por cima de tudo aqui)

- **Regra nº 0 — foto real do produto:** toda peça deriva da foto real do perfume anexada; sem foto modelo, parar e avisar. Hashtag nunca substitui a foto.
- **Sem marca de designer:** nenhuma hashtag com nome de marca de designer (ex.: nunca `#dior`, `#chanel`).
- **Sem preço quando esgotado:** a tag não promete preço nem disponibilidade que o catálogo não confirma.
- **CTA "comenta X que eu te mando" PROIBIDO pela regra 6:** hashtags não carregam pedido de comentário com palavra-chave. CTA é salvar / marcar uma amiga / WhatsApp (11) 95854-6078.
- **Metadados MiMi (Regra nº 3):** a imagem que a hashtag acompanha leva os metadados da MiMi.
- **Regra anti-repetição:** antes de montar o conjunto, conferir `~/workspace/qc/POSTADOS.md` / `POSTADOS.json` — conjunto de tags já usado para o mesmo perfume/tema não volta igual; rodar as tags de nicho por tema.
- **Visual:** fundo azul forte escuro #1A2E5A + sistema 60-30-10 (a hashtag não muda o visual, mas o post que ela acompanha segue o padrão).
- **Limite atual do Instagram: 5 hashtags por post.** A MiMi usa no máximo 5.

## Quando usar

- A legenda, o carrossel ou o reel está pronto e falta fechar as hashtags.
- O post ainda usa 20–30 tags genéricas e precisa do modelo 2026.
- Quer tags dimensionadas para onde a conta consegue rankear de verdade.

## O modelo: tamanho, não volume

O tamanho de uma tag é o total de posts nela. A estratégia é um mix para o post rankear nas pequenas e tocar nas maiores.

| Tier | Posts | Papel | Uso |
|---|---|---|---|
| Nicho | menos de 50 mil | onde uma conta pequena/média rankeia e fica visível por horas | 2–3 |
| Média | 50 mil – 500 mil | público aquecido, concorrência vencível | 1–2 |
| Ampla | 500 mil+ | só um toque de rótulo de categoria, rankeia por minutos | 0–1 |

**Padrão: 3–5 no total.** Nunca um bloco de 30.

## Passos

1. **Pegue o post.** Legenda, tema do carrossel ou assunto do reel + o perfume (do `catalogo-perfumes`, nunca inventado) e o público-alvo.
2. **Extraia os tópicos.** Os 3–5 tópicos reais do post: o perfume/notas, a comunidade do nicho, o formato, o resultado (ex.: fixação, ocasião, presente).
3. **Gere candidatas por tier.** Para cada tópico, proponha nicho, média e ampla. Nicho é específica e longa (`#perfumesarabesbrasil`, `#fixacao24h`); ampla é palavra comum (`#perfume`).
4. **Dimensione cada candidata.** Estime o tier pela especificidade (a API não expõe contagens — use julgamento e peça para confirmar a contagem na busca do app nas tags limítrofes). Descarte na hora qualquer tag genérica de fazenda de engajamento (`#follow4follow`, `#like4like`).
5. **Monte o conjunto.** 2–3 nicho + 1–2 média + 0–1 ampla, total 3–5. Sem o slot amplo se nada encaixar de verdade. Toda tag tem que combinar com o conteúdo.
6. **Confira o encaixe.** Rejeite tag popular fora do tema: o desencontro treina o algoritmo a mostrar o post para o público errado e derruba o alcance.
7. **Rode.** Varie o conjunto por tema, nunca um bloco único em todos os posts (conjuntos idênticos em muitos posts soam como automação). As médias podem ficar mais estáveis dentro de um pilar; as de nicho giram por tema.
8. **Saída.** O conjunto de 3–5, cada tag com tier e uma linha de motivo, + onde colocar (fim da legenda ou primeiro comentário).

## Formato de saída

```
Conjunto (4 tags):
  #perfumesarabesbrasil  nicho   a comunidade exata que o post serve
  #fixacaoquefica         nicho   longa, pouca rotatividade, rankeável
  #perfumeimportado       média   público aquecido e relevante
  #perfume               ampla   rótulo de categoria, um toque

Posição: fim da legenda ou primeiro comentário. Girar as de nicho por tema.
```

## Regras duras

- 3–5 tags no total. Nunca um bloco de 30.
- Toda tag descreve o conteúdo real. Nada de popular-fora-do-tema.
- No máximo 1 ampla; descarte se nada encaixar.
- Sinalizar e remover tags de fazenda de engajamento e qualquer tag sinalizada/conhecida como problemática.
- Hashtags no fim da legenda ou no primeiro comentário, nunca no meio da frase.
- Girar os conjuntos por tema; não entregar um bloco único para colar para sempre.
- Nunca hashtag de marca de designer; nunca hashtag que prometa preço de perfume esgotado.

## Anti-padrões (a skill recusa)

- Devolver 20–30 hashtags.
- "Pacote viral de hashtags" só com tags amplas genéricas.
- Tags fora do tema para perseguir público maior.
- Esconder 30 tags atrás de pontos para "parecer limpo".
- Conjunto só de amplas que uma conta pequena não rankeia.

## Recursos

- `references/sourcing-tactics.md` — como achar e dimensionar as candidatas (nicho, média, ampla, rotação).
- `instagram-claude/legenda/SKILL.md` — a legenda que as hashtags acompanham.
- `instagram-claude/plano/SKILL.md` — girar temas de tags ao longo da semana.

## Skills relacionadas

- `legenda` — escreve a legenda que as hashtags acompanham.
- `carrossel` — o carrossel cuja legenda carrega o conjunto.
- `plano` — rotação de temas de tags na semana.
- `audiencia` — quais tags estão viajando no nicho agora.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
