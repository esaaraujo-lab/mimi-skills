---
name: copy-cheiro-que-fica
description: Copy 'Cheiro que fica' da MAISON de MiMi — fórmula validada de legenda de produto (gancho de contraste, notas, ocasião, CTA por estoque).
---

# Copy "Cheiro que fica" — MAISON de MiMi

Fórmula de legenda de produto validada pelo Elton (3 textos enviados por ele em `~/workspace/user/files/upload*.txt`). Legenda de feed/post, não de carrossel v5 — o carrossel leva a estrutura dele; esta legenda acompanha.

## Fórmula (sempre nesta ordem)
1. **Gancho de contraste:** "Tem perfume [família] que some quando você sai da sala — e tem o perfume [família] que fica no ar, na roupa e na memória." (Variante curta, Nero: "Tem cheiro que chega antes de você.")
2. **Passeio pelas notas:** saída → coração → fundo, em 1–2 frases, com os verbos do perfume ("abre fresco", "esquenta", "fecha quente").
3. **Ocasião:** para que dia serve ("trabalho, jantar, encontro", "noites frias, encontros, eventos e festas").
4. **Fecho com o nome da família repetido:** "...e esse [família] fica no ar muito depois de você ir embora."
5. **CTA conforme o estoque:** em estoque → preço + ml + loja + WhatsApp; sem estoque → "No momento sem estoque: chama no WhatsApp (11) 95854-6078 e te aviso quando voltar." + link do produto.
6. **Pergunta final** (só nos 2 primeiros exemplos): "Qual é o seu cheiro: o fresco que acorda ou o quente que abraça?" / "Você usaria esse doce de dia ou guardaria para a noite?"
7. **Rodapé:** "Imagens criadas com IA a partir da foto real do produto." + hashtags da família (`#perfumeamadeirado #cheiroquefica #perfumeimportado`).

## Exemplos validados (texto integral nos arquivos)
- **Allure** (bc-001, amadeirado, sem estoque): `~/workspace/user/files/upload.txt` — "Tem perfume que some quando você sai da sala — e tem o perfume amadeirado que fica..."
- **Royal Blend Nero** (R$380, 100ml Extrait de Parfum, em estoque): `~/workspace/user/files/upload-127dff75.txt` — "Tem cheiro que chega antes de você." + "Uma sobremesa sofisticada de canela e baunilha..."
- **La Vie Est Belle** (bc-012, Amadeirado, sem estoque): `~/workspace/user/files/upload-28c8fd21.txt` — "Tem perfume floral doce que some... e tem o perfume floral doce que fica..."

## Regras
- Notas, preço, ml e estoque SEMPRE do `catalogo-perfumes/CATALOGO.json` — os txts são de 30/11/2026 e o estoque muda.
- Nunca nome de marca designer, só o nome do perfume (Regra nº 6).
- A fórmula é da legenda; não copiar o texto de um perfume para outro — só a estrutura.

## Procedimento

1. Conferir no `catalogo-perfumes/CATALOGO.json`: notas (saída/coração/fundo), família, preço, ml e estoque atuais — nunca dos txts de exemplo.
2. Conferir em `postados` se a mesma abertura/fecho já saiu para outro perfume; trocar a redação mantendo só a estrutura.
3. Escrever na ordem da fórmula: gancho de contraste → passeio pelas notas → ocasião → fecho com a família → CTA conforme o estoque → pergunta final (quando couber) → rodapé com hashtags da família.
4. Revisar: sem nome de marca designer, sem preço se sem estoque, CTA de WhatsApp quando esgotado.
5. A legenda acompanha a peça (feed/carrossel); a estrutura interna do carrossel continua sendo a da skill do formato.

## Relacionadas

`catalogo-perfumes` (notas/preço/estoque) · `copywriting` (escrita geral) · `legendas-instagram` (legenda) · `postados` (anti-repetição)
