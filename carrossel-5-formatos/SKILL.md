---
name: carrossel-5-formatos
description: Carrossel 5 Formatos da MAISON de MiMi — 5 formatos que fazem a pessoa deslizar até o final (o que caminha, o ícone que se mexe, o envelope, o zoom, do borrado ao nítido), adaptados às regras do QC, 1080x1350, a partir da foto real do produto.
---

# Carrossel 5 Formatos — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


Formato próprio da casa para segurar o deslize até o último slide, sem quebrar nenhuma regra da MiMi.

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo dono para `~/workspace/qc/` são APROVADAS e são o padrão de referência.

## 1. O que é

Cinco formatos de carrossel de feed 1080x1350 (4:5) em que alguma coisa muda de um slide para o outro e só se resolve no final — é a mudança que faz a pessoa continuar deslizando. Cada formato é uma técnica para UM carrossel inteiro: um carrossel usa UM formato, nunca os cinco juntos (um post = uma ideia só, ver `carrossel-fura-bolha` Passo 4).

Os 5 formatos:

1. **O que caminha** — um elemento contínuo atravessa de um slide para o outro; o olho segue para ver onde termina.
2. **O ícone que se mexe** — um ícone se desloca por uma trajetória tracejada que atravessa os cartões.
3. **O envelope** — envelopes que abrem um pouco mais a cada slide, revelando um segredo aos poucos.
4. **O zoom** — cada slide chega um pouco mais perto do mesmo assunto.
5. **Do borrado ao nítido** — a imagem fica mais nítida a cada slide.

## 2. Quando usar

Quando um carrossel novo precisa segurar o deslize até o final (lançamento, perfume sem estoque que precisa de atenção, curiosidade sobre notas). Escolher UM formato por carrossel, antes do storyboard. Não usar quando não houver foto real do produto — sem foto modelo, parar e avisar (Regra nº 0).

## 3. Como usar

### Formato base (vale para os 5)

- **Carrossel feed 1080x1350 (4:5), JPEG.** É o formato de todos os carrosséis aprovados da MiMi.
- **Slide 1 — Capa:** capa no padrão v5 (nome em serifada grande no topo, frasco no padrão J'adore, frase em itálico embaixo, "MAISON de MiMi" no rodapé) + uma linha que promete o final, sem entregar: "Desliza até o final — tem um segredo no último slide."
- **Último slide — Fechamento:** a resolução do formato + CTA permitido (ver "Legenda e fechamento" abaixo). O último slide tem que parecer do mesmo carrossel (mesma paleta, mesma tipografia).
- **Sistema visual:** fundo azul forte escuro #1A2E5A (base 60-30-10 — ver `sistema-cores-60-30-10/SKILL.md`; bege só como secundária ou no padrão J'adore explícito), luz suave, frasco integrado à cena (Regra nº 2), tipografia serifada MiMi, "MAISON de MiMi" sempre no rodapé.
- **Construção:** tudo com Pillow a partir da foto real do produto (foto do site em `~/workspace/qc/fotos-site/` ou foto aprovada do QC). Nunca escrever texto na imagem gerada — o texto é composto depois, no builder. Metadados da MiMi (Regra nº 3) em todos os slides. Conferir com `qc_check.py` antes de enviar ao dono.
- **Dados:** só os do catálogo (`CATALOGO.json`: 105 produtos, 44 em estoque, 61 esgotados, coleta 08/12/2026 10:13 UTC). Sem estoque = sem preço em lugar nenhum. Nunca inventar nota, família, preço, ml ou estoque.

### Formato 1 — O que caminha

**Mecânica:** um elemento contínuo atravessa de um slide para o outro. No exemplo dele, uma paisagem panorâmica contínua dividida em mini-slides; o olho segue para ver onde a paisagem termina.

**Adaptação MiMi:** o elemento contínuo é o CENÁRIO da foto do produto, nunca o frasco cortado. Pega a foto real em formato largo (frasco + caixa + pedra bege + elementos das notas) e divide em janelas 1080x1350 que deslizam sobre ela, com sobreposição entre as janelas para o olho acompanhar a continuidade. O frasco aparece inteiro na janela onde ele está — janelas cortadas de forma que o frasco nunca fique partido ao meio na borda (frasco cortado reprova no QC, Regra nº 1).

**Nº de slides:** 3–4 janelas + capa + fechamento.

**Como construir (Pillow):** foto base larga; `crop` de janelas 1080x1350 com passo fixo (ex.: deslocamento de 1/3 da largura por slide); a última janela enquadra o frasco inteiro + título e frase.

**Exemplo trabalhado — Chance bc-031:** panorama da foto do site (`fotos-site/bc-031.jpg`): pedra bege, caixa rosa No. 031 e frasco. Janela 1: pedra + caixa; janela 2: caixa + início do frasco; janela 3: frasco inteiro + "Chance" + "O cheiro da sorte que acompanha você". Fechamento: "Salva para lembrar" + WhatsApp (sem estoque, sem preço).

### Formato 2 — O ícone que se mexe

**Mecânica:** um ícone se desloca por uma trajetória tracejada que atravessa os cartões. No exemplo dele, 3 cartões com um avião/seta andando pela linha.

**Adaptação MiMi:** o ícone é um elemento pequeno DESENHADO com Pillow (gota, estrela dourada ou coração — nada de emoji colado por cima da foto) que anda por uma linha tracejada (desenhada em segmentos) sobre a mesma foto do produto. São 3 slides com a mesma base; só a posição do ícone muda — como um flipbook. A linha tracejada passa pela área de fundo, nunca por cima do rótulo, do número da Brand Collection ou do frasco. Na MiMi, as 3 paradas do ícone são as 3 camadas de notas: TOPO → CORAÇÃO → FUNDO.

**Nº de slides:** 3 cartões + capa + fechamento.

**Como construir (Pillow):** mesma foto base nos 3 slides; linha tracejada desenhada em segmentos com `ImageDraw` (o Pillow não tem linha tracejada nativa); ícone (elipse/estrela) desenhado em 3 posições pré-calculadas ao longo da linha; texto da parada em cada slide (a nota daquela camada).

**Exemplo trabalhado — Chance bc-031:** gota dourada andando pela linha tracejada. Parada 1: "TOPO · Marmelo e Toranja". Parada 2: "CORAÇÃO · Jacinto e Jasmim". Parada 3: "FUNDO · Almíscar, Íris, Cedro da Virgínia e Âmbar". Fechamento: "Unissex · EDP 25ml · Fixação de até 8h" + "Chama no DM ou no WhatsApp (11) 95854-6078" (sem preço — sem estoque).

### Formato 3 — O envelope

**Mecânica:** envelopes que abrem um pouco mais a cada slide, revelando um segredo aos poucos. No exemplo dele, 4 envelopes azuis em abertura progressiva.

**Adaptação MiMi:** o envelope é DESENHADO com Pillow (retângulo + aba triangular, nas cores da MiMi — azul forte escuro #1A2E5A com selo dourado (60-30-10; o azul é o da MiMi, não o do post original)) sobre a foto real do produto, que é a base full-bleed de todos os slides. A aba recua um pouco a cada slide e a foto vai sendo revelada por baixo — é uma máscara que abre, não uma foto colada sobre fundo (Regra nº 2). O segredo revelado aos poucos é uma informação real do perfume, um pedaço por slide.

**Nº de slides:** 4 (fechado → um pouco aberto → mais aberto → aberto) + capa + fechamento. O slide 4 é a foto totalmente revelada, sem envelope.

**Como construir (Pillow):** foto base full-bleed 1080x1350; envelope desenhado por cima com `ImageDraw` (retângulo + aba); a cada slide a aba recua (polígono menor) e o texto do segredo aparece na abertura; no último slide, sem envelope.

**Exemplo trabalhado — Chance bc-031:** slide 1: envelope fechado + "Tem um segredo aqui dentro". Slide 2: abre um pouco → "Marmelo e Toranja". Slide 3: abre mais → "Jacinto e Jasmim". Slide 4: aberto, foto revelada + "Chance" + "O cheiro da sorte que acompanha você". Fechamento: "Salva para lembrar" + WhatsApp.

### Formato 4 — O zoom

**Mecânica:** cada slide chega um pouco mais perto do mesmo assunto. No exemplo dele, 3 cartões rosa com zoom progressivo numa mão segurando um cartão.

**Adaptação MiMi:** 3 slides, cada um um crop estático da MESMA foto real, cada vez mais perto do frasco: cena inteira → frasco + caixa → close do frasco (o slide de detalhe do v5). O zoom é ENTRE slides estáticos de carrossel — não é movimento de vídeo. Atenção à Regra nº 4: zoom em vídeo é proibido ("a imagem fica se movimentando... esses efeitos não são aceito"); aqui não há vídeo, são 3 imagens paradas. O zoom nunca corta o frasco nem o rótulo: em todos os slides o frasco está inteiro e o número legível. Usar a foto original em alta resolução para o close não pixelar.

**Nº de slides:** 3 + capa + fechamento.

**Como construir (Pillow):** foto base em alta resolução; 3 crops centrados no frasco com escala crescente (ex.: 100% → 130% → 170% do enquadramento do frasco), redimensionados para 1080x1350; conferir que o rótulo "BRAND COLLECTION No. 031" continua legível no close.

**Exemplo trabalhado — Chance bc-031:** slide 1: cena inteira (caixa + frasco + pedra) + "Chance". Slide 2: frasco + caixa mais perto + "AS NOTAS" (topo/coração/fundo). Slide 3: close do frasco + "25ml · Até 8h". Fechamento: "Chama no DM ou no WhatsApp (11) 95854-6078" (sem preço — sem estoque).

### Formato 5 — Do borrado ao nítido

**Mecânica:** a imagem fica mais nítida a cada slide. No exemplo dele, 4 painéis do muito borrado ao nítido.

**Adaptação MiMi:** o borrado é SÓ o desfoque progressivo da MESMA foto revelando ela mesma — nunca foto colada sobre fundo desfocado. Atenção à Regra nº 2 e à "Regra do ffmpeg": foto colada sobre um fundo desfocado da própria foto É colagem e reprova no QC. Aqui não há colagem: é a foto base inteira, com `GaussianBlur` de raio decrescente (ex.: 24 → 12 → 5 → 0), até o último slide nítido. O texto fica nítido desde o slide 1, por cima — o que emerge é a foto, não o texto.

**Nº de slides:** 4 + capa + fechamento.

**Como construir (Pillow):** foto base 1080x1350; `ImageFilter.GaussianBlur` com raios 24, 12, 5 e 0; mesmo título e frase em todos os slides; último slide nítido com rodapé "MAISON de MiMi".

**Exemplo trabalhado — Chance bc-031:** slides 1–3: foto borrada em 24/12/5 + "Chance" + "O cheiro da sorte que acompanha você". Slide 4: foto nítida + mesmos textos + "Unissex · EDP 25ml · Fixação de até 8h". Fechamento: "Salva para lembrar" + WhatsApp (sem preço — sem estoque).

### Legenda e fechamento

- **Legenda:** voz da Moça dos Perfumes em primeira pessoa quando o tema é dica/verdade/conselho; nos carrosséis de perfume, a frase de causa + notas + dados do rodapé. Termina sempre com o bloco dos 4 links (regra 12 do BRAND-CONTEXT), nesta ordem:
 1. https://www.instagram.com/maison.demimi
 2. https://fabiana.eu.org
 3. https://www.facebook.com/marketplace/profile/100008582951979/
 4. https://www.facebook.com/mimi.mimostore
- **CTA permitido:** salvar ("Salva para lembrar na hora de escolher"), marcar amiga ("Marca aquela amiga que ama perfume doce"), compartilhar ("Manda para aquela amiga que precisa ler isso"), WhatsApp ("Chama no DM ou no WhatsApp (11) 95854-6078" — CTA de venda/aviso para sem estoque).
- **Exemplo de legenda — Chance bc-031 (sem estoque, sem preço):**

> O cheiro da sorte que acompanha você.
>
> Marmelo e toranja no topo, jacinto e jasmim no coração, almíscar, íris, cedro da Virgínia e âmbar no fundo. Unissex · EDP 25ml · Fixação de até 8h.
>
> Chama no DM ou no WhatsApp (11) 95854-6078
>
> https://www.instagram.com/maison.demimi
> https://fabiana.eu.org
> https://www.facebook.com/marketplace/profile/100008582951979/
> https://www.facebook.com/mimi.mimostore

## 4. Regras do QC que se aplicam

- **Regra nº 0 — Imagem Modelo:** toda imagem deriva da foto real do produto. Nunca inventar frasco, rótulo, cor ou formato. Nunca escrever texto na imagem gerada. Sem foto modelo, parar e avisar.
- **Regra nº 1 — padrão J'adore:** frasco centralizado, fundo bege claro, tipografia serifada, frasco inteiro e legível, número da Brand Collection certo.
- **Regra nº 2 — nunca colagem:** o perfume tem que estar integrado ao fundo, não colado nele. Foto sobre fundo desfocado É colagem e reprova (Regra do ffmpeg) — no formato 5, o borrado é só a mesma foto revelando a si mesma.
- **Regra nº 3 — metadados MiMi:** ver `mimi-criativos/BRAND-CONTEXT.md` (§7/§10) e a skill `qc` — nunca metadados de IA.
- **Regra nº 4 — movimento em vídeo:** o zoom do formato 4 e o desfoque do formato 5 são técnicas de slides ESTÁTICOS de carrossel. Nada disso vira movimento em vídeo — zoom, pan e tremor em vídeo são proibidos.
- Outras regras que este método toca: nunca nome de grife designer em post (só o nome do perfume — "Chance", nunca "Chanel Chance"; marcas, só as árabes); nunca inventar nota/família/preço/ml/estoque — tudo do `catalogo-perfumes` (`CATALOGO.json`); sem estoque = sem preço, CTA "chama no DM ou no WhatsApp (11) 95854-6078"; **regra 6: nunca pedir "comenta X que eu te mando o link"**.

## 5. O que NÃO fazer

- **Os 5 formatos num carrossel só** — um post = uma ideia só; escolher UM formato por carrossel.
- **CTA "comenta X que eu te mando"** — proibido pela regra 6. O CTA final do post original é exatamente esse formato — não copiar, mesmo que funcione para ele.
- **Frasco cortado ao meio na borda da janela** (formato 1) — o elemento contínuo é o cenário, nunca o frasco partido.
- **Foto colada sobre fundo desfocado** (formato 5) — é colagem e reprova; o borrado é só a mesma foto revelando a si mesma.
- **Zoom em vídeo** (formato 4) — o zoom aqui é entre slides estáticos; em vídeo, qualquer zoom é proibido pela Regra nº 4.
- **Ícone por cima do rótulo ou do número** (formato 2) — a trajetória passa pelo fundo, nunca cobre a informação do produto.
- **Envelope azul do exemplo dele** — as cores são as da MiMi (azul forte escuro #1A2E5A, selo dourado — 60-30-10), não as do post original.
- **Números do post original** — o post dele não traz números de alcance para citar; nada de prometer resultado ("vai segurar X%") sem dado verificado da MiMi.

## Fonte

- Adaptação criada em 03/12/2026 por ordem do dono ("Adicionar a skill de carrossel").

## Enriquecimento operacional (13/12/2026)

### Escolher e montar um dos 5 sem virar truque vazio
1. Sinal primeiro (comandos 101/117): o formato serve a permanência/deslize — capa promete resolução, slide 2 recaptura, último entrega. Sem promessa cumprível no último slide, trocar de formato.
2. Ficha pelo slug no catálogo + POSTADOS: formato, gancho, paleta e CTA inéditos; foto real em alta resolução (zoom/borrado exigem). Sem foto modelo, parar (Regra nº 0).
3. Um formato só, storyboard antes do builder: caminha = cenário contínuo, frasco nunca partido; ícone = 3 paradas topo→coração→fundo, trajetória fora do rótulo; envelope = máscara que revela a foto, não colagem; zoom = crops estáticos 100→130→170%, rótulo legível; borrado = GaussianBlur 24→12→5→0 da mesma foto, texto nítido desde o slide 1.
4. Builder Pillow reproduzível, texto composto fora da geração, metadados MiMi, `qc_check.py` 0 falhas, olhar a sequência deslizando no celular (a continuidade só se prova em sequência, não slide a slide).

### Exemplo da casa
Formato 2 com Lattafa Qaed Al Fursan (90ml, R$260, em estoque — conferir catálogo): gota dourada para em TOPO açafrão/abacaxi → CORAÇÃO jasmim/bálsamo de abeto → FUNDO oud/cedro/âmbar; preço só no fechamento, CTA salvar/WhatsApp. Se esgotar antes de postar, preço sai de tudo e CTA vira aviso DM/WhatsApp.

### Erros a evitar
- Cinco formatos num post, frasco cortado na janela, ícone sobre rótulo/número, envelope nas cores do post original.
- Borrado como foto sobre fundo desfocado (colagem, Regra nº 2) e zoom virando movimento de vídeo (Regra nº 4).
- CTA "comenta X" copiado da referência; prometer alcance sem dado da MiMi.

### Aceite
Um formato, resolução no último slide, frasco inteiro/legível em todos, dados do catálogo, QC 0 falhas, gancho+paleta registrados no POSTADOS.

## Carrossel viral em 1 minuto — método adaptado (27/12/2026)

Método, sem copiar texto/arte: 1) achar carrossel alto engajamento
no nicho perfume; 2) analisar formato — gancho, estrutura de
slides, CTA — nunca copiar conteúdo; 3) adaptar ao nicho MiMi:
gancho forte, 1 ponto por slide, pouco texto, exemplo real,
CTA salvar/DM/WhatsApp. Funil "comenta X" descartado.

Teste 27/12: referência de formato do nicho, sem copiar conteúdo.
28.264 likes/194 comentários (14/03/2026) — promessa-lista na
capa, 1 perfume por slide, CTA salvar. Adaptado MiMi 7 slides
1080x1350 "5 árabes para conhecer uma vez": capa promessa +
salvar, Khamrah/Ameerat/Qaed/Bareeq/Chants foto real catálogo
26/12 qtd 2 cada, notas/fixação catálogo, sem preço em tela,
resumo salvável + CTA DM/WhatsApp. QC zoom rótulos legíveis,
frasco natural apoiado, `qc_check.py` APROVADO 0 falhas.
Peça `qc/gerados/carrossel-viral-1min-27-12/`, não postada.
Hooks G242–G244 em `ganchos-virais`.

---
## Checklist anti-erro de carrossel — método MiMi (27/12/2026)

Procedimento próprio da casa, reescrito: antes de fechar qualquer
carrossel, passar o pente fino em duas frentes. Erro achado =
corrige na fonte, nunca aprova com ressalva.

**Design que lê no celular**
- Hierarquia clara: 1 ideia por slide, título grande legível,
  subtítulo curto, respiro — tela cheia de texto reprova.
- Contraste analisado antes; nada de cor que briga com o frasco
  nem enfeite que rouba o produto. Bonito que não lê, reprova.
- Slides diferentes entre si: enquadramento, fundo e função
  mudam a cada slide; repetir a mesma cena reprova.
- Foto real do catálogo integrada, nunca banco de imagens nem
  frasco genérico; gancho visual na capa (frasco bem apresentado,
  proporção natural, tampa íntegra e opaca).
- **Dupla capa**: slide 2 também funciona como capa — reabre a
  dúvida/promessa para quem entrou pelo meio do carrossel.

**Conteúdo que avança**
- Promessa concreta na capa, sem vagueza; cada slide entrega um
  passo e abre curiosidade para o próximo (progressão, não lista
  solta nem tudo de uma vez).
- Exemplo real e dado real do catálogo (notas por andar, ml,
  fixação) — nada genérico, nada inventado.
- Gancho do banco da casa, um por vez, registrado; tema com
  interesse real do público MiMi (ocasião, dor, desejo).
- Fecho salvável e compartilhável: resumo comparável em um slide
  + CTA específico (salvar, DM/WhatsApp), nunca CTA genérica nem
  funil de comentário. Sem preço em tela; legenda em 2 versões.

Teste 27/12: carrossel 6 slides 1080x1350 Ameerat Al Arab 100ml
(catálogo 26/12 qtd 2, fixação 8–10h), dupla capa com dúvida de
fixação, progressão abertura→coração→fundo com notas do catálogo,
resumo salvável + CTA específico, sem preço em tela, foto real
integrada, enquadramentos variados. QC zoom tampa íntegra/rótulo
legível, `qc_check.py` APROVADO 0 falhas (2 avisos fundo vinho
intencional). Peça `qc/gerados/carrossel-anti-erro-27-12/`, não
postada; batalha das duas Muses pedida. Hooks G254–G256.

---

© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.

## Mescla dupla nota-cor (27/12/2026)
Este formato aceita a camada dupla nota-cor (`viral-diario-mimi`
tipo 27.1, paletas em `sistema-cores-60-30-10`): amostra abre, cena aplicada prova, virada troca a dupla. Texto só
topo, frasco real apoiado/integrado, preço nunca em tela, nunca
repetir dupla em slides seguidos.