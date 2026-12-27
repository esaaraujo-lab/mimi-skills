---
name: apresentacoes-pptx
display_name: Apresentações MiMi
description: Criar, ler ou editar apresentações .pptx da MAISON de MiMi — catálogo para lojistas, pitch da loja, relatórios e propostas — com a identidade visual da marca. Use quando o dono pedir deck, slides, apresentação ou .pptx.
---

# Apresentações PPTX — MAISON de MiMi

Adaptado da skill `pptx` (anthropics-skills, auditada e liberada). Scripts locais só manipulam arquivos — sem rede, sem envio de dados.

## Leia primeiro

- `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` — regras 0–12 da marca (valem por cima de tudo aqui).
- `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json` — dados reais dos perfumes. **Nunca inventar preço, ml, notas ou estoque.** Perfume esgotado: **sem preço em lugar nenhum**; no lugar, o CTA "chama no DM ou no WhatsApp (11) 95854-6078".
- `~/workspace/custom-skills/sistema-cores-60-30-10/SKILL.md` — paleta da marca.

## Identidade visual da MiMi no deck

- **Base:** azul forte escuro `#1A2E5A` (60%) + bege claro como secundária (30%) + acento dourado/creme (10%). O bege como base está cancelado — só como secundária ou no padrão J'adore explícito.
- **Tipografia:** títulos em serifada (Cambria ou Bookman Old Style — seguras no QA), corpo em Calibri ou Arial. Nunca Aptos.
- **Fotos:** só a foto real do produto (Regra nº 0 do QC). Nunca gerar frasco, nunca usar banco de imagem, nunca escrever texto dentro da imagem gerada — o texto vai em caixa de texto do slide. Nunca colar a foto num fundo (Regra nº 2): a imagem entra integrada, em tela cheia ou em moldura de foto real, sem margem/moldura de colagem.
- **Texto:** sem nome de marca designer em slide de Brand Collection; sem promessa de seguidor/venda; sem depoimento inventado; sem "comenta X que eu te mando".
- **Rodapé:** em decks comerciais, incluir os 4 links da loja (Regra nº 12 do BRAND-CONTEXT) no slide final: Instagram, loja fabiana.eu.org, Marketplace, Facebook.
- **Voz:** a Fabiana (Moça dos Perfumes) fala em primeira pessoa quando o deck é de venda/apresentação da loja; relatórios e catálogos falam como a loja.

## Ferramentas

Os scripts da skill original ficam em `~/workspace/pacote-skills-mimi/externas/2026-12-09/anthropics-skills/skills/pptx/scripts/`. Use-os como caixa-preta (não leia o código-fonte antes de tentar rodar).

| Tarefa | Como |
|---|---|
| Criar deck novo | Script `pptxgenjs` (Node, pré-instalado — não rodar `npm install` antes; só se o `require` falhar). Construir como deck estruturado: tema → layouts → seções → slides |
| Editar deck existente / template | Descompactar → editar `ppt/slides/slideN.xml` → rezipar (ver comandos abaixo) |
| Ler conteúdo | `python scripts/slide_text.py deck.pptx` |
| Ver layouts de um template | `python scripts/thumbnail.py template.pptx template-thumbs` (sempre passar o prefixo) |
| Validar o arquivo | `python scripts/office/validate.py deck.pptx` (com `--original src.pptx` se veio de template) |
| Converter p/ PDF (QA visual) | `python scripts/office/soffice.py --headless --convert-to pdf deck.pptx` + `pdftoppm -jpeg -r 150` |

## Criar com pptxgenjs — armadilhas

- Definir `pres.layout` antes de adicionar slides. Padrão `LAYOUT_16x9` = 10" × 5,625" (não 13,3").
- Cores hex **sem `#`** e sem alfa (`"1A2E5A"`, nunca `"#1A2E5A"` nem 8 dígitos — corrompe o arquivo). Translucidez: `transparency: 0-100` em fills/imagens.
- `pptxgenjs` muta os objetos de opções — nunca reutilizar o mesmo objeto `shadow`/opções em dois `add*`; criar um novo a cada vez.
- `letterSpacing` é ignorado — o correto é `charSpacing`. Sombra com `offset` negativo corrompe — usar `angle: 270` com offset positivo.
- Listas: `bullet: true` em cada item, nunca `•` literal; `breakLine: true` em todos menos o último; espaçar com `paraSpaceAfter`.
- Um `new pptxgen` por arquivo. `rectRadius` só funciona em `ROUNDED_RECTANGLE`.
- Todo `addText` sem `placeholder` precisa de `isTextBox: true`. Caixas de texto têm padding interno — `margin: 0` quando o texto precisa alinhar com forma/linha.
- Notas do apresentador: `slide.addNotes("...")`, nunca em caixa de texto.
- Gráficos sempre nativos (`addChart`), com título, rótulos de valor e cores da paleta MiMi. Em barra/coluna empilhada, `dataLabelPosition` só `ctr`, `inEnd` ou `inBase` (`outEnd` corrompe). Combo com eixo secundário precisa de `valAxes` **e** `catAxes` com 2 entradas cada.
- Depois de `writeFile`, rodar `validate.py` e corrigir no gerador, não no XML empacotado.
- `pres.company` e o `title` de `defineSlideMaster` vão sem escape p/ o XML — escrever `&amp;` no lugar de `&` ("MAISON de MiMi" não tem `&`, mas qualquer nome com `&` precisa).
- Ícones: renderizar `react-icons` p/ SVG, rasterizar com `sharp` (≥256px), inserir como `image/png;base64,`.

## Deck estruturado (padrão)

1. **Tema primeiro:** `THEME = { name, headFontFace, bodyFontFace, colors: { dk1, lt1, dk2, lt2, accent1…accent6, hlink, folHlink } }` com as cores MiMi. Depois de `writeFile`, aplicar com `applyTheme("deck.pptx", THEME)` (script `scripts/apply_theme.js`).
2. **Seções:** `pres.addSection({ title })` antes do primeiro slide da seção; `sectionTitle` em todo `addSlide`.
3. **Um layout por tipo de slide** (`defineSlideMaster`): capa, divisor de seção, só título, gráfico + comentário, tabela; variantes clara/escura. Rodapé, logo e número do slide vão no layout, nunca no slide.
4. **Preencher por nome:** `addSlide({ masterName, sectionTitle })` + `addText("…", { placeholder: "title" })`. Nome de placeholder errado falha em silêncio (caixa solta em 0,0).

## Editar deck existente

```bash
python3 -c "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall('unpacked')" deck.pptx
python scripts/add_slide.py unpacked/ slide2.xml --after slide2.xml # duplicar slide
python scripts/clean.py unpacked/ # após exclusões
(cd unpacked && rm -f ../out.pptx && zip -XrDy ../out.pptx .)
python scripts/office/validate.py out.pptx --original deck.pptx
```

- Fazer todo o trabalho estrutural (adicionar/excluir/reordenar) **antes** de editar o conteúdo dos slides.
- Nunca copiar um arquivo de slide à mão — usar `add_slide.py` (com `-o`, senão reescreve o original).
- Editar XML com `defusedxml.minidom` (ElementTree reescreve os prefixos e corrompe o deck).
- `.ppt` legado: converter primeiro com `soffice.py --headless --convert-to pptx`. `.potx` descompacta/empacota igual — manter a extensão.
- Ao excluir um slide com animação de um template, excluir também o `<p:timing>` dele.

## Conteúdo e fluxo

- **Uma mensagem por slide.** Estrutura em pirâmide: mensagem principal → resumo → seções → conclusão com próximos passos.
- Deck ao vivo: ~1,5 a 2 min por slide, tempo p/ perguntas. Pré-leitura precisa carregar a narrativa sozinha.
- Tamanhos: título 36–44pt bold, cabeçalho de seção 20–24pt, corpo 14–16pt, legenda 10–12pt. Margens mínimas 0,5"; gaps 0,3–0,5" consistentes.
- Todo slide precisa de um elemento visual (foto real do produto, gráfico, ícone, forma). Nada de slide só de texto.
- Não repetir o mesmo layout em todos os slides; variar colunas, cards e callouts. Não centralizar corpo de texto (só títulos). Não terminar título de slide com ponto.
- **Nunca** usar linha de acento sob títulos nem barras/faixas decorativas de cor (marca de slide gerado por IA). Separar cards com tom de fundo sutil, sombra ou ícone.
- Não deixar texto estourar a caixa: se não couber, cortar palavras, aumentar o container ou dividir o slide — nunca encolher abaixo de 14pt (corpo) / 10pt (legenda).

## Tipos de deck da MiMi

| Deck | Estrutura sugerida |
|---|---|
| Catálogo p/ lojistas | Capa → a loja (quem é a MiMi) → linhas (árabes, Brand Collection, cremes) → destaques por perfume (foto real + notas + preço **só se em estoque**) → condições → contatos (4 links) |
| Pitch da loja | Capa → problema/oportunidade → a MiMi → catálogo em números (105 perfumes, do CATALOGO.json) → diferenciais → próximos passos |
| Relatório (mensal/Instagram) | Capa → resumo executivo → números (ver `analytics-perfil`) → o que funcionou → próximos passos |

## QA (obrigatório)

1. **Conteúdo:** `python scripts/slide_text.py output.pptx` — conferir conteúdo, ordem, typos, preço/ml/notas contra o CATALOGO.json. Checar texto de placeholder restante: `grep -iE "lorem|ipsum|TODO|\[insert"`.
2. **Arquivo:** `python scripts/office/validate.py output.pptx` (com `--original` se veio de template). Corrigir no gerador.
3. **Visual:** converter p/ PDF + `pdftoppm`, inspecionar **todos** os slides: texto estourado/cortado (checar primeiro), sobreposições, contraste baixo, margens < 0,5", títulos em alturas diferentes entre slides do mesmo tipo, palavra/número quebrado em duas linhas, conteúdo de placeholder restante.

## Limitações

- Os scripts dependem de `pptxgenjs`, `python-pptx`, `Pillow`, `defusedxml`, `lxml`, LibreOffice e `pdftoppm` instalados nesta máquina — se algum faltar, avisar o dono em vez de improvisar outro caminho.
- Fontes fora da lista segura (Arial, Calibri, Cambria, Times New Roman, Courier New, Bookman Old Style, Century Schoolbook) renderizam com substituto no QA — o ajuste de texto na prévia é aproximado; deixar ~10% de folga.
- A validação não pega tudo que o PowerPoint recusa — o teste final é abrir no PowerPoint real.
- Não há integração com o Instagram: o deck é material de apoio/venda, não posta nada sozinho. Todo deck espera aprovação do dono antes de ir p/ lojista ou cliente.

## Ver também / Combina com

- [mimi-criativos](../mimi-criativos/SKILL.md) — o BRAND-CONTEXT (regras 0–12) vale por cima de tudo no deck: foto real, sem marca designer, sem promessa inventada.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — preço, ml, notas e estoque de qualquer slide vêm do CATALOGO.json; esgotado vai sem preço, com CTA de WhatsApp.
- [sistema-cores-60-30-10](../sistema-cores-60-30-10/SKILL.md) — a identidade visual do deck é a paleta 60-30-10 da marca (azul #1A2E5A 60%, bege 30%, dourado/creme 10%).
- [marca-mimi](../marca-mimi/SKILL.md) — o logo oficial vai no layout mestre do deck (rodapé/capa); nunca recriado nem recolorido.
- [foto-produto](../foto-produto/SKILL.md) — todo slide precisa de um elemento visual e a foto do produto é sempre a foto real; a foto-produto fornece as tomadas.
- [copywriting](../copywriting/SKILL.md) — os textos do deck de venda/pitch falam na voz da Fabiana em primeira pessoa; o copywriting rege essa escrita.

## Enriquecimento operacional (13/12/2026)

**Procedimento (deck da casa, do tema ao QA):**
1. Definir deck e audiência (catálogo p/ lojistas, pitch, relatório) e a mensagem de cada slide antes de abrir o gerador; dado de produto só do `CATALOGO.json`.
2. Tema MiMi primeiro (azul 60%, bege 30%, dourado/creme 10%; serifada + sans segura), layouts por tipo de slide e rodapé/logo no layout mestre.
3. Construir com as armadilhas conhecidas: hex sem `#`, objeto de opções novo a cada `add*`, `charSpacing`, gráfico nativo com cores da marca, foto real integrada sem colagem.
4. Editar deck existente pelo caminho estrutural (descompactar → XML → rezipar com os scripts), nunca copiando slide à mão.
5. QA em 3 camadas: conteúdo (`slide_text.py` + busca de placeholder), arquivo (`validate.py`) e visual (PDF + imagens de todos os slides).

**Exemplo da casa:** pitch com catálogo em números tirado do JSON vigente (105 perfumes na coleta registrada — conferir antes de citar) e destaque de perfume com foto real + notas, preço só se em estoque; esgotado entra sem preço e com CTA de aviso, igual ao post. Slide final com os 4 links na ordem da regra 12.

**Erros registrados a evitar:** hex com `#`/alfa corrompendo o arquivo; placeholder com nome errado falhando em silêncio; texto estourando caixa resolvido encolhendo fonte abaixo do mínimo; linha de acento decorativa sob título (marca de slide de IA); depoimento/promessa inventados; deck enviado a lojista sem aprovação do dono.

**Critério de aceite/QC:** validate limpo, todos os slides inspecionados visualmente, dados batendo com o catálogo e folga de ~10% para substituição de fonte. O teste final continua sendo abrir no PowerPoint real — declarar isso na entrega.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
