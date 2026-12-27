---
name: carrossel-bom-dia
description: Carrossel de bom dia da MAISON de MiMi — feed 1080x1350, 3 slides (capa/notas/fechamento), slot diário 07:30, a partir da foto real do produto.
---

# Carrossel Bom Dia — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo dono para `~/workspace/qc/` são APROVADAS e são o padrão de referência.

## 1. O que é

Carrossel de feed do slot diário de bom dia (**07:30**), 3 slides em 1080x1350: capa com a foto real do perfume + "Bom dia!", notas em 3 blocos, fechamento em azul-marinho com CTA de WhatsApp. É o companheiro de feed do story de bom dia das 07:20 (Tweet Tipo 1, skill `tweet`) — os dois saem na mesma execução, com marcadores próprios (`APROVADO-AAAA-MM-DD-0720-bom-dia.txt` para o story e `APROVADO-AAAA-MM-DD-0720-bom-dia-carrossel.txt` para este carrossel). Não confundir com o carrossel v5 (4 slides, skill `carrossel-perfume-v5`): o bom dia tem 3 slides, sem slide de detalhe nem de causa, e o fechamento é texto puro em azul-marinho, não foto.

## 2. Quando usar

- Todo dia, slot 07:30, um perfume do catálogo por dia (o da grade do mês).
- Quando não há carrossel de bom dia pronto para o perfume do dia.

## 3. Como usar

### Formato

- **Carrossel feed 1080x1350, 3 slides.** Modelo aprovado pelo dono em 01/12/2026 01:00: `~/workspace/qc/gerados/bom-dia-01-12-jadore/` (J'adore).

### Referências em ~/workspace/qc/

- `gerados/bom-dia-01-12-jadore/bom-dia-carrossel-slide-01-capa.jpg`
- `gerados/bom-dia-01-12-jadore/bom-dia-carrossel-slide-02-notas.jpg`
- `gerados/bom-dia-01-12-jadore/bom-dia-carrossel-slide-03-fechamento.jpg`
- Modelo de story do mesmo slot: `gerados/bom-dia-01-12-jadore/bom-dia-01-12-jadore-tweet-tipo1.jpg` (Tweet Tipo 1 — ver skill `tweet`).

### Sistema visual (medido nos 3 slides do modelo)

- **Slide 1 — capa:** foto real do produto no padrão J'adore (frasco centralizado sobre pedra bege, fundo bege claro, pêra e jasmim no J'adore — para outro perfume, os elementos da foto real dele). No topo, "Bom dia!" em serifada escura, e abaixo o nome do perfume em serifada grande ("J'adore"). Embaixo, sobre faixa inferior escurecida, a frase-canônica do perfume em itálico serifado creme ("O cheiro suave que abraça e fica") + rodapé "MAISON de MiMi". Nunca escrever texto por cima do frasco.
- **Slide 2 — notas:** fundo bege claro **#F1E9D6** (amostrado). No topo, bolinha circular com recorte da foto real do frasco, borda dourada **#CBAD51**. Rótulo "AS NOTAS" em dourado **#CFB157** (amostrado; usar #CBAD51). Três blocos centrados, um por linha olfativa: nome da nota em serifada bold grande azul-marinho **#102030** ("Pêra e melão", "Jasmim", "Almíscar e baunilha") + "na saída" / "no coração" / "no fundo" em serifada fina escura. Rodapé: "Nome · 25ml por R$70,00" + "MAISON de MiMi". Só as notas do catálogo — nunca inventar nota.
- **Slide 3 — fechamento:** fundo azul-marinho escuro **#102030** (amostrado, exato). Filete dourado curto no topo. Frase grande em serifada creme ("O dia começa com o cheiro que abraça.") + subfrase em itálico ("J'adore — o suave que fica o dia todo."). CTA em dourado bold: "Chama no WhatsApp (11) 95854-6078" + "fabiana.eu.org" em creme. Rodapé "MAISON de MiMi".
- **Tipografia:** serifada (NotoSerifDisplay) em tudo; o CTA do fechamento é a única parte em bold dourado. Ver `legendas-instagram` para os pisos de tamanho.

### Como criar um bom dia inédito

1. Escolher o perfume do dia na grade + conferir `catalogo-perfumes/CATALOGO.json` (notas, ml, preço, estoque) e `~/workspace/qc/POSTADOS.json` (o perfume já teve bom dia? a frase já foi usada?).
2. Foto modelo: a foto real do produto (`~/workspace/qc/fotos-site/` ou a foto do v5 dele). Sem foto modelo, parar e avisar (Regra nº 0).
3. Slide 1: foto padrão J'adore + "Bom dia!" + nome do perfume + a frase-canônica DELE (a do v5/causa dele — nunca a frase de outro perfume; cada perfume tem a sua; se não tem frase própria, criar uma nova na voz da Fabiana e registrar no POSTADOS).
4. Slide 2: as 3 notas principais do catálogo (uma por linha olfativa: saída/coração/fundo) + preço/ml no rodapé — **só se estiver em estoque**.
5. Slide 3: frase nova de bom dia (nunca repetir a do modelo nem a de outro dia — conferir POSTADOS) + subfrase + CTA WhatsApp + site.
6. Metadados da MiMi (Regra nº 3), QC (`qc_check.py --tipo carrossel`), enviar ao dono para aprovação. Nada é publicado nem agendado sem ele aprovar.

### Legenda

Voz da Fabiana, 1ª pessoa, curta: saudação de bom dia + o que o perfume causa de manhã + preço/ml (só em estoque) + CTA WhatsApp + os 4 links (regra 12). Nunca "comenta X" (regra 6).

## 4. Regras do QC que se aplicam

- **Regras nº 0–3 do QC:** foto real como modelo; padrão J'adore; nunca colagem; metadados da MiMi. Ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc`.
- **Regra 11:** perfume sem estoque vai sem preço em lugar nenhum — no slide 2, o rodapé vira só "Nome · 25ml" (sem preço) e o CTA passa a ser "chama no DM ou no WhatsApp (11) 95854-6078".
- **Regra 6:** nunca pedir "comenta X que eu te mando o link".
- **Regra 12:** os 4 links (Instagram, loja, Marketplace, Facebook) em toda postagem, nesta ordem.

## 5. O que NÃO fazer

- Usar a frase "O cheiro suave que abraça e fica" (ou "O dia começa com o cheiro que abraça") para outro perfume — cada perfume tem a sua frase; repetir frase é repetir post.
- Repetir o perfume, a frase ou a cor de fechamento do bom dia anterior — conferir POSTADOS antes.
- Slide de detalhe ou de causa (isso é v5, não bom dia); preço no slide 1 ou 3; preço em qualquer lugar se o perfume está sem estoque.
- Foto gerada sem modelo real; texto por cima do frasco; metadados de IA ou ausentes.
- Postar ou agendar sem o marcador de aprovação do dia.

Ver também: `tweet` (story de bom dia 07:20, Tipo 1), `carrossel-perfume-v5` (estrutura capa/notas), `sistema-cores-60-30-10` (azul #1A2E5A vs. azul-marinho #102030 — o fechamento do bom dia usa o #102030 do modelo, não o #1A2E5A).

## Enriquecimento operacional (13/12/2026)

### Montar o bom dia do dia
1. Perfume da grade + catálogo (notas/ml/preço/estoque) + POSTADOS (já teve bom dia? frase já usada? cor de fechamento anterior?). Gancho pergunta/identidade/história (`ganchos-virais` §4.1); erro/desafio de manhã, não.
2. Slide 1 capa: foto real integrada, "Bom dia!" + nome + frase-canônica DELE (sem frase própria, criar nova voz Fabiana e registrar; a do J'adore não migra). Slide 2 notas: 3 blocos saída/coração/fundo só do catálogo, rodapé nome·ml·preço só em estoque (esgotado: só nome·ml, CTA DM/WhatsApp). Slide 3 fechamento #102030: frase nova + subfrase + CTA WhatsApp + fabiana.eu.org.
3. Story companheiro 07:20 Tweet Tipo 1 sai na mesma execução, marcadores próprios por peça; um caminho por slot (agendado OU marcador, nunca os dois).
4. Builder Python da foto real, texto fora da geração e nunca sobre o frasco, metadados MiMi, `qc_check.py --tipo carrossel` 0 falhas, olhar no celular, aprovação/semana aprovada, POSTADOS com frase e paleta.

### Erros a evitar
- Slide de detalhe/causa (isso é v5), preço no slide 1/3 ou em esgotado, repetir perfume/frase/cor do dia anterior.
- Foto gerada sem modelo, colagem/blur, metadado de IA, CTA "comenta X", legenda sem os 4 links.
- Confundir azul de fechamento #102030 (modelo bom dia) com base #1A2E5A do 60-30-10 sem registrar a escolha.

### Aceite
3 slides completos, dados do catálogo, frase inédita registrada, QC 0 falhas.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
