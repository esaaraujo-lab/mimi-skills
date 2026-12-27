---
name: foto-produto
description: Fotos de produto da MAISON de MiMi a partir da foto real — lista de tomadas por slot (hero, ângulo, escala, detalhe, em uso, lifestyle), curadoria das referências, checagem de fidelidade contra o produto real e veredito manter/talvez/rejeitar. Use quando precisar de foto de produto nova (nova cor, embalagem trocada, refresh de estação, foto para a página da loja ou anúncio) sem ensaio fotográfico.
---

# Foto de Produto — MAISON de MiMi

> **Adaptação MiMi das regras da casa (valem por cima de tudo):** `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4).
> - **Regra nº 0 (IMAGEM MODELO):** toda foto deriva SEMPRE da foto real do produto anexada; sem foto-modelo, parar e avisar. **Nunca gerar imagem aleatória.**
> - **Nunca escrever texto na imagem gerada** — texto é composto depois, no builder (`imagem-python`).
> - Sem marca de designer; sem preço quando esgotado (ver `catalogo-perfumes` antes de qualquer preço).
> - CTA "comenta X que eu te mando" **PROIBIDO** pela regra 6, sem exceção.
> - Metadados MiMi (Regra nº 3) em toda imagem entregue; imagem boa sem metadados é corrigida, nunca descartada.
> - Regra anti-repetição: conferir `postados` antes de criar — gancho, texto ou visual já usado não volta.
> - Cores: fundo azul forte escuro #1A2E5A + 60-30-10 (`sistema-cores-60-30-10`); voz da Fabiana em 1ª pessoa em qualquer copy.
> - Padrão visual: J'adore (Regra nº 1) salvo ordem em contrário do dono.
>
> **Fonte e licença:** adaptado de `make-product-photos`, do repositório GooseWorks (`goose-skills`, drafts/marketing/make-product-photos/SKILL.md) — MIT License, Copyright (c) 2026 GooseWorks. Só o texto do SKILL.md foi adaptado; **nada** foi importado de lá: sem `media_proxy.py`, sem scrapers (`shared/*scraper*`, reddit-post-finder, linkedin-profile-post-scraper), sem `screenshot.js`/playwright. **A foto de produto NÃO vai para GooseWorks/Fal** — a rota da MiMi é Python/Pillow a partir da foto real (`imagem-python`) ou IA com chave própria (`imagem-ia`, `imagem-flux`), sempre por pedido do dono.

## O que você recebe

- Uma **lista de tomadas** por slot da página (hero, ângulo alternativo, escala, detalhe, em uso, lifestyle), com composição, luz, cena e proporção — acordada antes de qualquer geração.
- Um **cartão de estilo da casa** derivado das fotos aprovadas da MiMi (padrão J'adore), confirmado uma vez e salvo.
- O **conjunto de fotos** como a página que ele preenche: cada foto com uso, veredito (**manter / talvez / rejeitar** + motivo nomeado) e quem conferiu (a olho, ou só por comparação com a referência).
- "O que não deu para fazer e por quê".

## Antes de começar — regras duras

1. **Honestidade:** a cena mostra só o que o produto fisicamente é e faz — tamanho, conteúdo, acabamento, cor e uso — a partir do catálogo (`catalogo-perfumes`), das fotos reais e da confirmação do dono. Nunca um resultado que o produto não entrega; nunca uma característica que ele não tem.
2. **Referências:** só fotos reais DESTE produto exato, tamanho e cor; nunca texto gráfico, outro tamanho, duplicata ou imagem gerada anterior.
3. **Custo:** nada gera antes do "sim" do dono ao custo informado (crédito/chave), item por item, sem somar por conta própria; a hero roda primeiro; cada refação é um novo "sim".
4. **Pessoas:** qualquer foto com pessoa ou parte do corpo (mãos incluídas) precisa do aval do dono; nenhuma semelhança real sem autorização; nenhuma criança.
5. **Aprovação:** só as fotos que o dono escolher entram no kit aprovado; nada é publicado nem enviado à loja sem a aprovação dele.
6. **Nada de GooseWorks/Fal:** a geração usa a rota MiMi (`imagem-python` primeiro; IA só com chave própria e por pedido do dono).

## Passos

### 1. Checagem de ajuste — dá para fotografar isto com honestidade?
Ler o catálogo (`catalogo-perfumes`): notas, preço, ml, estoque, família. Perfume é produto físico fotografável. Se faltar dado, perguntar ao dono — nunca inventar.

### 2. Curar as fotos reais — a maior alavanca
Separar cada foto do produto: **só produto, deste tamanho/cor** (usável) · **gráfico com texto** (nunca referência) · **outro tamanho/variante** · **duplicata** · **possivelmente gerada** (imagem anterior de IA — conferir contra o QC e o `POSTADOS.json`). Foto sem procedência clara: perguntar ao dono se alguma foi feita com IA. Oferecer só os slots que as fotos usáveis sustentam; para cada slot faltante, nomear o desbloqueio ("uma foto de celular do verso sobre lençol branco") e um substituto (ex.: a hero em outro corte).

### 3. Estilo da casa
Se já existe cartão salvo (padrão J'adore), mostrar e perguntar "continua valendo?". Sem cartão, derivar das fotos aprovadas do QC e confirmar uma vez com o dono. **Referência ≠ âncora:** só as melhores fotos reais do produto vão como referência; uma hero gerada aprovada serve só como âncora de estilo descrita em palavras (ângulo, luz, corte, fundo), nunca como referência de imagem. Nunca um perfume irmão ou outra cor como referência (vazamento de cor).

### 4. Propor a lista de tomadas — slots, não estilos
Montar a partir da superfície (página da loja, anúncio, feed, stories): hero, ângulo alternativo, escala (frasco ao lado de objeto de referência), detalhe (rótulo, tampa, borrifador), em uso, lifestyle. Aplicar as regras "Não …" da marca; checagem de honestidade em cada cena. Infográficos e texto sobre imagem NÃO são este trabalho. Deixar o dono editar a lista.

### 5. Montar as chamadas e o custo
Por tomada: produto, slot, prompt (composição, luz, fundo, espaço de respiro, o que NÃO pode aparecer), até 6 referências curadas (mesmo ângulo primeiro). Mostrar cada custo um por um, exatamente como informado. Esperar o "sim" do dono.

### 6. Hero primeiro, depois o resto
Gerar a hero sozinha. Conferir a fidelidade dela antes de gastar o resto — bloqueio ou defeito para o dono antes de continuar. Nunca reenviar uma geração enfileirada (paga de novo).

### 7. Conferir cada saída contra o produto real
Em toda imagem: honestidade primeiro, depois partes, rótulo e texto (o rótulo tem que ler exatamente igual — OCR é pista, não verdade), silhueta, cor, escala, mãos, física, fundo, acabamento, estilo da casa. Qualquer distorção de rótulo descarta a peça — só ela é refeita. Sem conferência a olho, marcar "não conferido a olho" e dar checklist do que a comparação não resolveu.

### 8. Apresentar o conjunto e a escolha
Como a página: slot, foto, uso, veredito e motivo, quem conferiu. Recomendar a ordem da página (ao lado da hero atual, se houver). Dizer "gerado a partir das suas fotos do produto".

### 9. Registrar a decisão
- **Aprovadas (só as que o dono escolher):** entram no kit aprovado do QC; registrar em `POSTADOS.json` quando publicadas.
- **Rejeitadas:** arquivar sem motivo escrito que vire regra — regra duradoura dita pelo dono nas palavras dele vai para o aprendizado da marca, uma ideia por vez.
- **Cartão de estilo confirmado:** salvar como documento da marca com data.

## Portões de aprovação

1. **Lista de tomadas** — acordada antes de qualquer custo.
2. **Custo** — o "sim" do dono; hero primeiro; cada refação com novo "sim".
3. **Aval** — para qualquer pessoa ou parte do corpo, confirmação do dono a cada vez.
4. **Escolha final** — só o que o dono escolher entra no kit. Publicar é ato dele.

## Pronto quando

Você colocaria as fotos aprovadas na página da loja hoje, sem editar — e nenhuma foto marcada "manter" falha na sua própria conferência de fidelidade: tamanho, forma, partes, rótulo, texto, cor, acabamento e escala certos, nada implícito que o produto não faz.

## Fora do escopo

- Criativo de anúncio, infográfico, texto sobre imagem — ver `imagem-python` / `copy-anuncios`.
- Vídeo de produto — ver `reels-narrados`, `reels-transicoes`, `stop-motion`.
- Postar ou enviar à loja — ato do dono. Retoque ou remoção de fundo de foto real; line-up de cores num só quadro.

Ver também: `imagem-python` (rota padrão), `imagem-ia`, `imagem-flux`, `qc`, `catalogo-perfumes`, `postados`, `master-criacao-imagem`.
Ver também: `blender-mockup-perfume` (mockup 3D no padrão J'adore como estudo de cena antes do ensaio) e `blender-3d` (cenário 3D de apoio).

## Enriquecimento operacional (13/12/2026)

### Slots MiMi por superfície (propor só os que a foto real sustenta)
| Superfície | Slots | Proporção |
|---|---|---|
| Página da loja | hero, ângulo, detalhe (rótulo/tampa/borrifador), escala | a da página; frasco inteiro |
| Feed v5/bom dia | capa, notas (texto no builder), detalhe, causa | 1080x1350 |
| Story/Tweet Tipo 1 | bolinha do frasco + frase/notas/preço | 720x1280 |
| Reel/capa | hero 9:16 nativa, detalhe p/ Girl Zoom In | 1080x1920 |
| Anúncio | hero + detalhe (texto fora da foto) | formato do anúncio (`copy-anuncios`) |

### Procedimento enxuto
1. Curar referências: só foto real deste produto/tamanho/cor; gráfico com texto, outra variante, duplicata e gerada anterior fora. Procedência duvidosa → perguntar ao dono.
2. Lista de tomadas com cena/luz/espaço de respiro e o que NÃO aparece (mão/pessoa só com aval; texto/logo/marca d'água nunca). Custo item a item, "sim" do dono antes de gerar; hero primeiro.
3. Conferir cada saída contra o produto: rótulo lê exatamente igual (OCR é pista, olho decide), silhueta, cor, escala, física, fundo integrado sem colagem. Veredito manter/talvez/rejeitar com motivo nomeado; "não conferido a olho" declarado quando for o caso.
4. Aprovadas entram no kit QC com metadados MiMi; publicadas registram no POSTADOS. Rejeitada não vira regra sem o dono dizer nas palavras dele.

### Exemplo
Qaed Al Fursan (R$260, 90ml — conferir catálogo): hero da foto real sustenta reel Morning Routine corrigido e v5; detalhe do rótulo sustenta zoom. Bareeq Al Dahab (R$257, 100ml, laranja/bergamota/oud): carrossel tem só 3 slides no QC (falta a causa) — slot faltante se nomeia e se pede foto/beat, não se inventa slide.

### Erros a evitar
- Perfume irmão/outra cor como referência (vazamento de cor); hero gerada aprovada como referência de imagem (só âncora de estilo em palavras).
- Prometer característica que o catálogo não confirma (fixação, nota, resultado) na cena ou na copy.
- Enviar à loja/postar sem escolha do dono; apagar foto enviada por ele.

### Aceite
Conjunto apresentável como a página que preenche, nenhum "manter" falhando fidelidade, custo e desbloqueios nomeados.

### Padrão visual adotado (24/12/2026)
Foto de produto segue o padrão oficial em `mimi-criativos` § Padrão visual MiMi / Padrão ADOTADO: elementos de cena só das notas do catálogo, frasco pousado em superfície clara, imagem fundida ao ambiente, proporção preservada, fundos e cores alternados entre peças, texto sempre visível com teste de legibilidade. Exemplo aprovado: pack Sapatinho bc-124 no QC.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
