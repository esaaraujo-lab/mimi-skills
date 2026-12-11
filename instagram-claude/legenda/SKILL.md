---
name: instagram-claude-legenda
description: Escrever a legenda do Instagram da MiMi — a linha que sobrevive ao corte de 125 caracteres, o corpo, o pedido único e os 4 links. Use quando for escrever legenda de feed, reel ou carrossel.
---

# Legenda — instagram-claude/legenda

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc`. Voz: Fabiana, 1ª pessoa. CTA "comenta X" PROIBIDO (regra 6). Fonte: `ig-caption` + `ig-caption-writer` do pacote do Claude, adaptadas.

## 1. Primeiro, decida o trabalho da legenda

- **Trabalho A — o vídeo já fisgou.** O Reel carrega o gancho nos 2 primeiros segundos. A legenda NÃO é um segundo gancho: é o pedido, o contexto que faz o pedido fazer sentido e as palavras que as pessoas buscam.
- **Trabalho B — a legenda é o conteúdo.** Foto, imagem única ou capa de carrossel que abre um loop. Aqui a linha 1 é o gancho: concreta, curta, cortada num precipício, não no meio da frase.

## 2. A forma

```
Linha 1   125 caracteres visíveis. Trabalho A: o pedido, direto.
          Trabalho B: o gancho. Nunca saudação, nunca hashtag,
          nunca emoji como primeiro caractere.
Corpo     parágrafos curtos, 1 linha em branco entre eles. 2 a 6.
          É aqui que vivem as palavras de busca (nome do perfume,
          notas, ocasião — sempre do catálogo, nunca inventado).
Pedido    UM só: salvar, marcar uma amiga OU WhatsApp (11) 95854-6078.
          Nunca dois. Nunca "comenta X que eu te mando".
Links     os 4 da regra 12, nesta ordem, no fim de TODA postagem:
          Instagram, fabiana.eu.org, Marketplace, Facebook.
Hashtags  no máximo 5, na própria linha no fim — ou nenhuma.
```

Limite: 2.200 caracteres; quase nada precisa disso. 600 caracteres que entregam valem mais que 1.800.

## 3. Lint antes de entregar

```bash
python3 ~/workspace/custom-skills/instagram-claude/legenda/caption.py legenda.txt
python3 ~/workspace/custom-skills/instagram-claude/legenda/caption.py legenda.txt --keywords "perfume árabe,fixação"
```

O script mostra a janela visível de 125 caracteres como o feed mostra e verifica 8 pontos (gancho na linha 1, sem hashtag no início, 1 pedido só, sem "comenta X", links da regra 12, preço só se em estoque). Ler a caixa antes de ler o resto.

## 4. O que NÃO fazer

- Linha 1 com saudação ("Bom dia, amores"), hashtag ou emoji.
- Pedido duplo ("salva e comenta") ou pedido de comentário com palavra-chave.
- Preço de perfume esgotado; marca de designer; dado fora do catálogo.
- Hashtag demais (máximo 5) ou legenda sem os 4 links.
- Texto de anúncio — a Fabiana fala como quem testou na pele, não como loja.

Ver também: `copy-cheiro-que-fica` (fórmula de legenda validada), `ganchos-virais` (banco de 33 ganchos), `catalogo-perfumes` (dados).
