---
name: design-canvas
display_name: Design Canvas MiMi
description: Design de canvas e poster para peças da MAISON de MiMi — capas, banners e stories com filosofia visual, grade tipográfica e paletas P01–P12. Use quando for criar uma peça estática (capa de carrossel, banner, poster) do zero. Texto final é composto no builder, nunca dentro da imagem gerada.
---

# Design de Canvas — MAISON de MiMi

> Fonte adaptada: `canvas-design` (Anthropic Skills, pacote externo 2026-12-09).
> Auditoria de segurança: LIBERADA. Leia antes: `mimi-criativos/BRAND-CONTEXT.md`
> (regras 0–12), `qc/REGRAS.md` (QC 0–4) e `sistema-cores-60-30-10/SKILL.md`
> (paletas P01–P12).

## O que é — e o que NÃO é

- **É:** design de peça estática (capa, banner, poster, story) em 2 passos:
 filosofia visual → expressão no canvas (PNG/PDF). Grade, cor, forma,
 composição e hierarquia — com texto mínimo, só como acento visual.
- **NÃO é:** gerador de frasco nem de foto de produto. O frasco vem SEMPRE da
 foto real (`foto-produto`); a peça final é montada em Python
 (`imagem-python`, rota preferencial). Esta skill define **o que** a peça é
 (filosofia, grade, paleta, hierarquia) e **como** ela se compõe — não inventa
 o produto.

## Regras da marca (valem por cima da fonte)

1. **Regra 0 — foto real como base.** Sem foto modelo, parar e avisar. Nunca
 inventar frasco, rótulo, cor ou formato; nunca usar foto de banco de imagem.
2. **Regra nº 2 — nunca colagem.** O perfume tem que estar integrado ao fundo,
 não colado sobre ele (nem sobre fundo desfocado da própria foto). A peça é
 uma cena única: ou a foto real no seu cenário, ou o frasco nascendo junto
 com o fundo, com luz, sombra e reflexo coerentes.
3. **Paletas SÓ P01–P12**, rotação sem repetir em posts seguidos do mesmo
 formato; registrar a paleta em `POSTADOS.md`/`.json`. Base 60% azul forte
 #1A2E5A (P01 é a padrão); bege só como secundária ou no padrão J'adore
 explícito (P02).
4. **Texto na imagem: NÃO.** A fonte original pede "texto mínimo como acento
 visual" — na MiMi, a imagem gerada é limpa, sem texto. Título, frase e
 rótulos são compostos depois, no builder (`imagem-python`,
 `legendas-instagram`). O que esta skill define é **onde** o texto vai
 (zona livre, hierarquia, tamanho relativo), não o texto em si.
5. **Padrão J'adore (Regra nº 1 do QC)** é a referência de qualidade para foto
 com perfume (frasco centralizado sobre pedra bege, fundo bege claro, pêra e
 jasmim, serifada, "O cheiro suave que abraça e fica") — mas peça nova exige
 padrão visual novo, não repetição do J'adore.
6. **Metadados MiMi (Regra nº 3 do QC)** em toda imagem entregue (Make Xiaomi,
 Model 2207117BPG, Artist/Copyright/Software Maison de MiMi, ImageDescription
 com fabiana.eu.org, DateTime, sem GPS). Corrigir com `qc_check.py --fix`.
7. **Sem nome de marca designer; sem "comenta X que eu te mando"; preço só
 quando em estoque** (sem estoque: sem preço em lugar nenhum, CTA "chama no
 DM ou no WhatsApp (11) 95854-6078"). **Voz da Fabiana** quando a peça falar
 em primeira pessoa. **Anti-repetição:** conferir `POSTADOS` — gancho, texto,
 cor e CTA nunca repetem. **4 links** ao fim de toda postagem (Instagram,
 loja fabiana.eu.org, Marketplace, Facebook).
8. **Formatos MiMi:** carrossel (4:5), story/Reel 1080x1920 (9:16),
 post (1:1). Nada fora disso sem motivo.

## Fluxo em 2 passos (adaptado da fonte)

### Passo 1 — Filosofia visual (.md, 4–6 parágrafos)

Nomear o movimento (1–2 palavras) e articular como ele se manifesta em espaço,
forma, cor, escala, ritmo, composição e hierarquia — sem virar layout ou
template. **Adaptação MiMi:** a filosofia já nasce amarrada a UMA paleta
P01–P12, a UM formato e a UM perfume do catálogo (com notas, ml, preço e
estoque verificados em `catalogo-perfumes` — nunca inventar).

Exemplos da fonte, traduzidos para a MiMi:

| Movimento (fonte) | Leitura MiMi |
|---|---|
| Concrete Poetry — forma monumental, geometria ousada, texto raro e poderoso | Capa de lançamento (P09 preto+dourado / P11 cobalto+dourado): blocos de cor, frasco monumental, zona de título vazia para o builder |
| Chromatic Language — a cor como sistema de informação | Verdade = tom claro / mentira = tom escuro da mesma paleta (P01, P04, P05, P06, P02 — ver `carrossel-verdade-mentira`) |
| Analog Meditation — textura, respiro, negativo vasto | Bom dia / boa noite (P01, P05, P07): foto respirando, nada competindo com o frasco |
| Organic Systems — formas arredondadas, crescimento modular | Guia de presente / curiosidades (P03, P07, P10): agrupamentos suaves, notas olfativas como elementos |
| Geometric Silence — grade, precisão, negativo dramático | Capa editorial (P02 bege J'adore / P08 azul+coral): grade suíça, frasco ancorado, respiro |

### Passo 2 — Expressão no canvas

- **Uma página por peça** (PNG ou PDF), altamente visual, 90% design / 10%
 texto essencial — e, na MiMi, esses 10% ficam **fora** da imagem gerada
 (vão para o builder). O canvas entregue é a **cena sem texto**.
- **Grade tipográfica:** definir margens, zonas (título, frasco, frase, rodapé
 "MAISON de MiMi" em dourado ou creme) e respiro antes de desenhar. Nada sai
 do canvas, nada se sobrepõe — elementos com separação clara. Tipografia:
 **serifada para títulos** (padrão J'adore) + sans limpa para apoio; no
 máximo 2 famílias por peça.
- **Fontes:** usar as fontes OFL locais da fonte original (`canvas-fonts/`
 no pacote externo) ou as já aprovadas no perfil; nunca baixar fonte de origem
 duvidosa nem usar fonte que imite marca designer.
- **Execução preferencial em Python** (regra do dono: Python/Pillow antes de
 qualquer outra rota) — ver `imagem-python` e seus scripts reais. A filosofia
 desta skill orienta; o Pillow executa.
- **Segunda passada (da fonte):** refinar, não adicionar — apertar composição,
 espaçamento e cor até ficar coeso; se a vontade for desenhar mais um elemento,
 parar e perguntar como o que já existe fica mais preciso.
- **Multi-página:** só quando pedida (ex.: carrossel longo) — cada página uma
 variação do mesmo movimento, nunca repetição; ver `carrossel-longo-10-slides`.

## Semente conceitual (da fonte)

Antes do canvas, identificar o fio sutil do pedido (a ocasião, a sensação que
o perfume causa — "vender o que o perfume CAUSA, não o frasco"): ele vive na
forma, na cor e na composição, sem se anunciar. Quem conhece sente; os demais
só veem uma peça bonita.

## Limitações

- Não gera frasco, foto nem texto final — define direção e composição; a
 execução é `imagem-python` / `foto-produto` e o texto é do builder.
- Não substitui o QC: toda peça passa por `qc` (Regras 0–4) antes de ir para
 `POSTADOS`.
- PDF é entregável de apresentação/arquivo, não de postagem — o Instagram
 recebe PNG/JPG com metadados MiMi.
- A fonte original sugere "baixar qualquer fonte necessária" — na MiMi, só
 fontes OFL locais/aprovadas.

## O que ficou de fora da fonte original e por quê

- **"Texto mínimo dentro da arte"** (texto como acento visual, tipografia
 gigante): vetado pela Regra 0 — na MiMi a imagem gerada é limpa; o texto é
 composto depois. A skill mantém só a **zona** do texto.
- **"Baixar qualquer fonte necessária":** restrito a fontes OFL locais.
- **Ênfase repetida em "mestre / incontáveis horas / museu":** cortada —
 verborragia; o QC atesta a qualidade.
- **Referências a filme/jogo/livro como tema:** fora do escopo — o tema é
 sempre um perfume do catálogo ou a Fabiana.

## Skills relacionadas

- `imagem-python` — execução da peça (rota preferencial)
- `foto-produto` — a foto real do produto
- `mimi-criativos` — roteiro, carrossel, legenda, stories (BRAND-CONTEXT)
- `sistema-cores-60-30-10` — paletas P01–P12 e rotação
- `legendas-instagram` — texto sobre imagem (regras de legibilidade)
- `qc` — Regras 0–4, aprovação final
- `postados` — conferir antes de criar (anti-repetição)
- `arte-algoritmica` — fundos/texturas generativos para o canvas

## Ver também / Combina com

- [sistema-cores-60-30-10](../sistema-cores-60-30-10/SKILL.md) — toda peça nasce amarrada a uma paleta P01–P12 com rotação; a cor é decisão de marca antes do desenho.
- [mimi-criativos](../mimi-criativos/SKILL.md) — o BRAND-CONTEXT (regras 0–12) é a fundação: foto real, anti-colagem, metadados e voz da Fabiana valem por cima do canvas.
- [foto-produto](../foto-produto/SKILL.md) — o frasco da peça vem sempre da foto real; o canvas define a cena, a foto-produto fornece o produto.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — a filosofia visual já nasce amarrada a um perfume do catálogo, com notas, ml, preço e estoque verificados, nunca inventados.
- [carrossel-perfume-v5](../carrossel-perfume-v5/SKILL.md) — o canvas define a capa e a direção visual do carrossel v5 (4 slides, 1080x1350), cuja estrutura de slides é a do v5.
- [curiosidades-perfumes](../curiosidades-perfumes/SKILL.md) — o movimento "Organic Systems" desta skill é a linguagem visual dos guias e curiosidades (P03, P07, P10), com agrupamentos suaves para as notas olfativas.
- [mitos-verdades](../mitos-verdades/SKILL.md) — o movimento "Chromatic Language" desta skill é o sistema das séries verdade/mentira: tom claro para verdade, tom escuro para mentira, na mesma paleta.
- [copywriting](../copywriting/SKILL.md) — o canvas define onde o texto vai (zona, hierarquia, tamanho); o texto em si é escrito pelo copywriting, na voz da Fabiana.

## Enriquecimento operacional (13/12/2026)

**Procedimento (direção antes do desenho):**
1. Fixar o trio: um perfume do catálogo (dados conferidos), um formato MiMi e uma paleta P01–P12 fora da repetição do formato.
2. Filosofia visual curta: movimento nomeado + como ele vira espaço/forma/cor/ritmo — sem virar template nem repetir o padrão J'adore.
3. Grade antes da arte: margens, zonas de título/frasco/frase/rodapé e respiro definidos; a zona do texto é desenhada, o texto não entra na imagem gerada.
4. Executar em Python/Pillow a partir da foto real integrada (Regras nº 0 e 2); segunda passada refina e corta, não adiciona elemento.
5. QC: hierarquia legível no tamanho final, no máximo 2 famílias tipográficas, metadados MiMi, paleta e peça registradas em POSTADOS.

**Exemplo da casa:** capa de lançamento em "Concrete Poetry" (P09 preto+dourado ou P11 cobalto+dourado, frasco monumental, zona de título vazia para o builder) × bom dia em "Analog Meditation" (P01/P05/P07, foto respirando). J'adore (No.007, R$70, pêra/jasmim — conferir catálogo) segue como régua de qualidade, não como layout a clonar.

**Erros registrados a evitar:** texto mínimo "como acento" dentro da arte (vetado na MiMi); colagem com moldura/margem; fonte baixada de origem duvidosa ou imitando grife; bege como base por padrão; peça nova com o mesmo visual da anterior trocando só o perfume; preço de esgotado ou grife designer na peça.

**Critério de aceite/QC:** cena única integrada, hierarquia clara a 1 olhar, zonas respeitadas pelo builder, `qc_check.py` 0 falhas e anti-repetição conferida. Se precisa explicar a composição, ela não está pronta.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
