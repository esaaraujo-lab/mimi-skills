---
name: carrossel-edits-tecnicas
description: Técnicas do tutorial Edits (Olga Lehner) adaptadas aos carrosséis da MAISON de MiMi — regra aprovada pelo dono em 02/12/2026.
---

# Carrossel Edits — Técnicas do Tutorial Olga Lehner — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


("ESSE CARROSSEL ESTÁ VIRALIZANDO!" — como fazer carrossel viral no app Edits).
Aprovado pelo dono em 02/12/2026 ("Aprovo a técnica") — vira REGRA para os
carrosséis da MiMi, adaptada abaixo. Teste de referência (J'adore, 4 slides,
1080x1350, EXIF MiMi): `~/workspace/qc/gerados/edits-tecnicas-jadore/`.

## 1. O que é



## 2. Quando usar

Quando um carrossel v5 (ou variação) precisa dos recursos do tutorial Olga Lehner: fontes, bloco amarelo de destaque e estrelas. As técnicas são reproduzidas em Python/Pillow — o app Edits não é usado.

## 3. Como usar

### As 4 técnicas (adaptadas à MiMi)


### 1. Foto da galeria
No Edits: (+) → Carrossel → escolher a foto da galeria.
Na MiMi: a foto é SEMPRE a foto real do produto (QC Regra nº 0 — nunca gerar
imagem aleatória, nunca alterar frasco, rótulo, cor ou formato). Os 4 slides
derivam da foto real; o texto é desenhado por cima em Python/Pillow, nunca
na imagem gerada.

### 2. Texto com fontes em alta
No tutorial: fontes Classic, Strong e Poppins, com ajuste de altura de linha.
Na MiMi:
- **Poppins Bold** nos ganchos, no preço e no CTA.
- **Poppins Regular** nos detalhes (notas, ml, fixação).
- **Serif** (DejaVu Serif itálico) na frase de marca — ex.: "O cheiro suave
 que abraça e fica" (padrão J'adore, Regra nº 1).
- Altura de linha 1,35×.
- Fontes Poppins salvas em `~/workspace/qc/gerados/edits-tecnicas-jadore/fonts/`
 (Poppins-Bold.ttf, Poppins-Regular.ttf, baixadas do Google Fonts).

### 3. Amarelo #FFF3C6 como destaque
No tutorial: digitar o hex #FFF3C6 no seletor de cor e aplicar ao texto.
Na MiMi: o amarelo vira **bloco de destaque arredondado ATRÁS do texto**
(gancho, preço, telefone) — nunca a cor do texto, que fica ilegível sobre o azul forte escuro #1A2E5A da MiMi (base 60-30-10). O amarelo pálido #FFF3C6 como bloco de destaque precisa ser revalidado sobre o azul escuro.

### 4. Estrelas ao redor do texto
No tutorial: emojidb.org → buscar "Star" → copiar → colar no Edits ao redor
do texto.
Na MiMi: estrelas ⭐ e ✨ ao redor dos ganchos, do preço e do CTA,
renderizadas com a fonte Noto Color Emoji (já instalada no sandbox) — os
mesmos glifos do emojidb.org, sem precisar do site.

## 4. Regras do QC que se aplicam

- QC Regra nº 0: foto real do produto, nunca texto na imagem gerada.
- QC Regra nº 1: padrão J'adore (frasco centralizado, pedra bege, fundo bege claro — bege só aqui, no padrão J'adore; a base das peças novas é o azul #1A2E5A, 60-30-10).
- QC Regra nº 2: perfume integrado ao fundo, nunca colagem.
- QC Regra nº 3: metadados da MiMi em todos os slides (ver `mimi-criativos/BRAND-CONTEXT.md`, §7/§10, e a skill `qc`).
- Sem nome de grife designer (só o nome do perfume; marcas árabes liberadas).
- Sem CTA "comenta X que eu te mando" (regra 6). CTA final: WhatsApp
 (11) 95854-6078 ou "Chama no DM".
- Sem preço em perfume sem estoque (CTA "te aviso quando voltar").
- Formato: carrossel, 4 slides (capa / notas / detalhe / causa).

## 5. O que NÃO fazer

- O app Edits em si: é aplicativo de celular, não instala no sandbox — as
 técnicas são reproduzidas em Python/Pillow sobre as fotos reais.
- O CTA final do tutorial ("salva e segue"): na MiMi vira WhatsApp/DM.
- A cor amarela como cor de texto (ilegível sobre o azul forte escuro #1A2E5A; revalidar o bloco #FFF3C6 sobre o azul).

## Relacionadas

`carrossel-perfume-v5` · `carrossel-5-formatos` · `novos-criativos` (regras de texto) · `adaptacoes-externas` (origem do tutorial)

## Enriquecimento operacional (13/12/2026)

### Aplicar as 4 técnicas sem importar o app nem o CTA dele
1. Base é o v5 do perfume (dono: `carrossel-perfume-v5`); aqui só entram fonte, bloco de destaque e estrelas. Ficha pelo slug + POSTADOS antes: gancho/paleta novos, técnica não salva peça repetida.
2. Tipografia: Poppins Bold no gancho/preço/CTA, Regular nos detalhes, serifada itálica na frase de marca, altura de linha 1,35×. Conferir a fonte renderizada no slide final — fallback silencioso já enganou em outra rota (Remotion, 09/12).
3. Amarelo #FFF3C6 só como bloco arredondado atrás do texto, nunca cor do texto; revalidar contraste sobre o fundo da peça (azul #1A2E5A ou paleta 60-30-10 da edição) em tamanho de celular.
4. Estrelas ⭐/✨ com parcimônia ao redor de gancho/preço/CTA, nunca sobre frasco, rótulo ou número. Texto composto no builder Pillow, metadados MiMi, `qc_check.py` 0 falhas.

### Exemplo da casa
Chants Tenderina (100ml, R$250, em estoque — conferir catálogo; topo bergamota/cítricos, coração jasmim/rosa/laranja, fundo sândalo/baunilha): gancho em Poppins Bold sobre bloco #FFF3C6, preço no slide do perfume, estrelas só no CTA final. Esgotou: bloco do preço sai, entra CTA de aviso.

### Erros a evitar
- Amarelo como cor de texto (ilegível), estrela virando poluição ou cobrindo o rótulo.
- CTA "salva e segue" do tutorial ou "comenta X" — na MiMi é salvar/marcar/DM/WhatsApp.
- Usar o app Edits como rota: a técnica é reproduzida em Python sobre a foto real.

### Aceite
4 slides legíveis no celular, contraste do bloco provado, frasco intacto, dados do catálogo, QC 0 falhas.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
