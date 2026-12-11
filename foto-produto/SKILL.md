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
> - Padrão visual: J'adore (Regra nº 1) salvo ordem em contrário do Elton.
>
> **Fonte e licença:** adaptado de `make-product-photos`, do repositório GooseWorks (`goose-skills`, drafts/marketing/make-product-photos/SKILL.md) — MIT License, Copyright (c) 2026 GooseWorks. Só o texto do SKILL.md foi adaptado; **nada** foi importado de lá: sem `media_proxy.py`, sem scrapers (`shared/*scraper*`, reddit-post-finder, linkedin-profile-post-scraper), sem `screenshot.js`/playwright. **A foto de produto NÃO vai para GooseWorks/Fal** — a rota da MiMi é Python/Pillow a partir da foto real (`imagem-python`) ou IA com chave própria (`imagem-ia`, `imagem-flux`), sempre por pedido do Elton.

## O que você recebe

- Uma **lista de tomadas** por slot da página (hero, ângulo alternativo, escala, detalhe, em uso, lifestyle), com composição, luz, cena e proporção — acordada antes de qualquer geração.
- Um **cartão de estilo da casa** derivado das fotos aprovadas da MiMi (padrão J'adore), confirmado uma vez e salvo.
- O **conjunto de fotos** como a página que ele preenche: cada foto com uso, veredito (**manter / talvez / rejeitar** + motivo nomeado) e quem conferiu (a olho, ou só por comparação com a referência).
- "O que não deu para fazer e por quê".

## Antes de começar — regras duras

1. **Honestidade:** a cena mostra só o que o produto fisicamente é e faz — tamanho, conteúdo, acabamento, cor e uso — a partir do catálogo (`catalogo-perfumes`), das fotos reais e da confirmação do Elton. Nunca um resultado que o produto não entrega; nunca uma característica que ele não tem.
2. **Referências:** só fotos reais DESTE produto exato, tamanho e cor; nunca texto gráfico, outro tamanho, duplicata ou imagem gerada anterior.
3. **Custo:** nada gera antes do "sim" do Elton ao custo informado (crédito/chave), item por item, sem somar por conta própria; a hero roda primeiro; cada refação é um novo "sim".
4. **Pessoas:** qualquer foto com pessoa ou parte do corpo (mãos incluídas) precisa do aval do Elton; nenhuma semelhança real sem autorização; nenhuma criança.
5. **Aprovação:** só as fotos que o Elton escolher entram no kit aprovado; nada é publicado nem enviado à loja sem a aprovação dele.
6. **Nada de GooseWorks/Fal:** a geração usa a rota MiMi (`imagem-python` primeiro; IA só com chave própria e por pedido do Elton).

## Passos

### 1. Checagem de ajuste — dá para fotografar isto com honestidade?
Ler o catálogo (`catalogo-perfumes`): notas, preço, ml, estoque, família. Perfume é produto físico fotografável. Se faltar dado, perguntar ao Elton — nunca inventar.

### 2. Curar as fotos reais — a maior alavanca
Separar cada foto do produto: **só produto, deste tamanho/cor** (usável) · **gráfico com texto** (nunca referência) · **outro tamanho/variante** · **duplicata** · **possivelmente gerada** (imagem anterior de IA — conferir contra o QC e o `POSTADOS.json`). Foto sem procedência clara: perguntar ao Elton se alguma foi feita com IA. Oferecer só os slots que as fotos usáveis sustentam; para cada slot faltante, nomear o desbloqueio ("uma foto de celular do verso sobre lençol branco") e um substituto (ex.: a hero em outro corte).

### 3. Estilo da casa
Se já existe cartão salvo (padrão J'adore), mostrar e perguntar "continua valendo?". Sem cartão, derivar das fotos aprovadas do QC e confirmar uma vez com o Elton. **Referência ≠ âncora:** só as melhores fotos reais do produto vão como referência; uma hero gerada aprovada serve só como âncora de estilo descrita em palavras (ângulo, luz, corte, fundo), nunca como referência de imagem. Nunca um perfume irmão ou outra cor como referência (vazamento de cor).

### 4. Propor a lista de tomadas — slots, não estilos
Montar a partir da superfície (página da loja, anúncio, feed, stories): hero, ângulo alternativo, escala (frasco ao lado de objeto de referência), detalhe (rótulo, tampa, borrifador), em uso, lifestyle. Aplicar as regras "Não …" da marca; checagem de honestidade em cada cena. Infográficos e texto sobre imagem NÃO são este trabalho. Deixar o Elton editar a lista.

### 5. Montar as chamadas e o custo
Por tomada: produto, slot, prompt (composição, luz, fundo, espaço de respiro, o que NÃO pode aparecer), até 6 referências curadas (mesmo ângulo primeiro). Mostrar cada custo um por um, exatamente como informado. Esperar o "sim" do Elton.

### 6. Hero primeiro, depois o resto
Gerar a hero sozinha. Conferir a fidelidade dela antes de gastar o resto — bloqueio ou defeito para o Elton antes de continuar. Nunca reenviar uma geração enfileirada (paga de novo).

### 7. Conferir cada saída contra o produto real
Em toda imagem: honestidade primeiro, depois partes, rótulo e texto (o rótulo tem que ler exatamente igual — OCR é pista, não verdade), silhueta, cor, escala, mãos, física, fundo, acabamento, estilo da casa. Qualquer distorção de rótulo descarta a peça — só ela é refeita. Sem conferência a olho, marcar "não conferido a olho" e dar checklist do que a comparação não resolveu.

### 8. Apresentar o conjunto e a escolha
Como a página: slot, foto, uso, veredito e motivo, quem conferiu. Recomendar a ordem da página (ao lado da hero atual, se houver). Dizer "gerado a partir das suas fotos do produto".

### 9. Registrar a decisão
- **Aprovadas (só as que o Elton escolher):** entram no kit aprovado do QC; registrar em `POSTADOS.json` quando publicadas.
- **Rejeitadas:** arquivar sem motivo escrito que vire regra — regra duradoura dita pelo Elton nas palavras dele vai para o aprendizado da marca, uma ideia por vez.
- **Cartão de estilo confirmado:** salvar como documento da marca com data.

## Portões de aprovação

1. **Lista de tomadas** — acordada antes de qualquer custo.
2. **Custo** — o "sim" do Elton; hero primeiro; cada refação com novo "sim".
3. **Aval** — para qualquer pessoa ou parte do corpo, confirmação do Elton a cada vez.
4. **Escolha final** — só o que o Elton escolher entra no kit. Publicar é ato dele.

## Pronto quando

Você colocaria as fotos aprovadas na página da loja hoje, sem editar — e nenhuma foto marcada "manter" falha na sua própria conferência de fidelidade: tamanho, forma, partes, rótulo, texto, cor, acabamento e escala certos, nada implícito que o produto não faz.

## Fora do escopo

- Criativo de anúncio, infográfico, texto sobre imagem — ver `imagem-python` / `copy-anuncios`.
- Vídeo de produto — ver `reels-narrados`, `reels-transicoes`, `stop-motion`.
- Postar ou enviar à loja — ato do Elton. Retoque ou remoção de fundo de foto real; line-up de cores num só quadro.

Ver também: `imagem-python` (rota padrão), `imagem-ia`, `imagem-flux`, `qc`, `catalogo-perfumes`, `postados`, `master-criacao-imagem`.
Ver também: `blender-mockup-perfume` (mockup 3D no padrão J'adore como estudo de cena antes do ensaio) e `blender-3d` (cenário 3D de apoio).
