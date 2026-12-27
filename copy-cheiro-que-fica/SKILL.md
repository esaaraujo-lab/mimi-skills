---
name: copy-cheiro-que-fica
description: Copy 'Cheiro que fica' da MAISON de MiMi — fórmula validada de legenda de produto (gancho de contraste, notas, ocasião, CTA por estoque).
---

# Copy "Cheiro que fica" — MAISON de MiMi

Fórmula de legenda de produto validada pelo dono (3 textos enviados por ele em `~/workspace/user/files/upload*.txt`). Legenda de feed/post, não de carrossel v5 — o carrossel leva a estrutura dele; esta legenda acompanha.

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

## Enriquecimento operacional (13/12/2026)

**Procedimento (fórmula sem virar cópia):**
1. Ficha do perfume no `CATALOGO.json` (notas, família, preço, ml, estoque atuais) — os txts validados são estrutura, não fonte de dado.
2. Conferir em `postados` se abertura/fecho/pergunta já saíram; manter a ordem da fórmula trocando a redação, o verbo das notas e a ocasião.
3. Escrever: contraste some × fica → passeio saída/coração/fundo em 1–2 frases → ocasião concreta → fecho com a família → CTA pelo estoque → pergunta final quando couber → rodapé/hashtags da família.
4. Notas ausentes no catálogo (7 produtos) → sem passeio de notas inventado: sensação/ocasião apenas, ou pergunta ao dono. Esgotado → sem preço em lugar nenhum.
5. Revisar contra as proibições: sem grife designer, sem CTA "comenta X", sem promessa de fixação além do catálogo.

**Exemplo da casa:** Royal Blend Nero (R$380, 100ml Extrait, em estoque na validação — conferir catálogo) usa a variante curta "Tem cheiro que chega antes de você."; Allure e La Vie Est Belle, sem estoque nos exemplos, fecham com aviso de volta em vez de preço. A mesma estrutura, três redações — é isso que se reutiliza.

**Erros registrados a evitar:** copiar o texto de um perfume para outro trocando só o nome; preço/ml de txt antigo com estoque já mudado; família citada diferente da do catálogo; pergunta final repetida em toda legenda; legenda de produto colada dentro do carrossel v5, que tem estrutura própria.

**Critério de aceite/QC:** cada afirmação rastreável ao catálogo, abertura/fecho não repetidos, CTA coerente com o estoque do dia e voz da casa. Se a fórmula não couber sem inventar nota, ela não se aplica àquele perfume.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
