---
name: instagram-claude-viral
description: Pesquisar o que está funcionando agora no nicho de perfume e montar o swipe file da MiMi. Use quando for buscar reels virais, entender por que um post foi longe ou decidir o que fazer a seguir.
---

# Viral — instagram-claude/viral

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc`. Fonte: `ig-viral` + `ig-hook-extractor` do pacote do Claude, adaptadas. Rodar 1x por mês, não todo dia — fórmulas duram uma estação.

## 1. A ideia que faz isso valer a pena

**Views brutos não são evidência.** Uma conta com 2 milhões de seguidores fazendo 400 mil views teve uma terça-feira quieta. Uma conta com 4 mil seguidores fazendo 400 mil views achou alguma coisa — e essa coisa é copiável.

Tudo aqui é ranqueado pelo **múltiplo de outlier**: views divididas pela mediana recente da própria conta. Acima de 3x é sinal. Abaixo de 1,5x é o dia normal daquela conta e não ensina nada, por maior que seja o número.

Colete contas **dentro de ~10x do tamanho da MiMi** (@maison.demimi: 133 seguidores, post mais curtido do período com 4 curtidas). Uma fórmula que funciona com 2M de seguidores muitas vezes funciona *porque* tem 2M de seguidores.

## 2. Passo 1 — as contas

6 a 12 contas (pedir ao Elton ou propor e aprovar):

- **4 diretas** — mesmo nicho, mesma oferta, um pouco à frente.
- **4 adjacentes** — nicho diferente, mesmo público. É daqui que os formatos são emprestados antes de chegarem ao nicho.
- **2 a 4 grandes** — bem maiores, só para formato, nunca para cadência ou tom.

Peça também a coleção de **Salvos** do Elton — é o corpus mais rápido e relevante que existe, já filtrado pelo gosto dele.

## 3. Passo 2 — ir olhar

Usar o que a sessão tiver (navegador, `instagram-cli`, busca). **Nunca logar no Instagram pelo Elton nem pedir a senha dele.** Não existe API para isso e não precisa — o volume é pequeno o suficiente para ler.

Para cada reel/carrossel anotado: conta, seguidores, mediana recente, views, gancho (fórmula), estrutura, objetivo. Depois:

```bash
python3 ~/workspace/custom-skills/instagram-claude/viral/swipe.py coletados.tsv --out ~/workspace/qc/swipe.md
```

O script ranqueia pelo múltiplo de outlier, nomeia a fórmula de gancho de cada um e escreve o swipe file. O arquivo da MiMi vive em `~/workspace/qc/swipe.md` (não em `~/.claude/instagram/` como no original).

## 4. Passo 3 — extrair o gancho (hook extractor)

De um URL ou legenda viral, devolver: qual fórmula de gancho usa, a estrutura exata, por que funcionou, o objetivo principal e um modelo em branco para preencher com a voz da Fabiana. O modelo em branco vira entrada para `ganchos-virais` (banco da casa) — nunca copiar o gancho alheio tal qual.

## 5. Regras da MiMi

- O swipe file da MiMi **manda mais que qualquer lista genérica** — é a evidência própria do nicho.
- **Nunca copiar formato alheio sem adaptar:** foto real do produto, sem marca de designer, sem preço se esgotado, CTA "comenta X" proibido, fundo azul #1A2E5A + 60-30-10.
- **Anti-repetição:** gancho que já entrou no `ganchos-virais` ou no `POSTADOS` não volta.
- **Não prometer o que o swipe não prova:** com 133 seguidores, "provado pelos números da MiMi" não existe — a prova é o múltiplo de outlier externo + a aprovação do Elton.

Ver também: `viral-mundial` (10 regras virais + roteiros), `ganchos-virais` (banco de 33), `formatos-pesquisados` (8 formatos da semana de 05/12).
