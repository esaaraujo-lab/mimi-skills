---
name: boa-noite
description: Boa noite diária da MAISON de MiMi — slot 22:00, story/feed a partir da foto real do ensaio da Fabiana (foto full-bleed, header tweet ou paleta 60-30-10 amostrada da foto); o carrossel La Nuit está cancelado e o ritual de 7 slides é outra skill.
---

# Boa Noite — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo dono para `~/workspace/qc/` são APROVADAS e são o padrão de referência.

## 1. O que é

A peça diária do slot **22:00**: a Moça dos Perfumes (Fabiana) desejando boa noite com o perfume da noite — sempre a partir de uma foto real do ensaio dela segurando o frasco, nunca de imagem gerada. Três formatos próprios (abaixo) + o story Tweet Tipo 1 como fallback quando não há foto de ensaio nova. Não confundir com: o carrossel La Nuit Trésor (`~/workspace/qc/carrossel/la-nuit-tresor-boa-noite/`) — **CANCELADO pelo dono em 01/12/2026, nunca postar**; e o carrossel ritual de 7 slides com horários — esse é a skill `boa-noite-ritual`, formato ocasional, não o slot diário.

## 2. Quando usar

- Todo dia, slot 22:00, com o perfume da noite da grade (de preferência um perfume noturno: oriental, gourmand, oud, âmbar — notas de fundo quentes).
- Quando há foto nova do ensaio da Fabiana com o perfume da noite.

## 3. Como usar

### Formato

- **Story/feed a partir da foto do ensaio, 1080x1350 no modelo (recompor a 1080x1920 para story 9:16 com crop de cobertura full-bleed, sem colagem — Regra do ffmpeg).** Modelos aprovados no QC em 01/12/2026, todos com La Nuit Trésor (bc-069) e as fotos de `~/workspace/qc/ensaio-fotos/la-nuit-tresor/` — ver `~/workspace/qc/gerados/boa-noite-la-nuit/VARIANTES-BOA-NOITE.md` (6 variações) e `gerar-variantes.py` (script Pillow reprodutível).

### Referências em ~/workspace/qc/

- `gerados/boa-noite-la-nuit/boa-noite-hoje-30-11-storymodel.jpg` — formato A (foto full-bleed + frase)
- `gerados/boa-noite-la-nuit/boa-noite-carrossel-estilo-tweet.jpg` — formato B (foto full-bleed + header tweet)
- `gerados/boa-noite-la-nuit/boa-noite-60-30-10.jpg` — formato C (paleta 60-30-10 amostrada da foto)
- `gerados/boa-noite-la-nuit/boa-noite-tweet-tipo1-stories.jpg` e `boa-noite-tweet-tipo2.jpg` — fallback Tweet (ver skill `tweet`)
- `gerados/boa-noite-la-nuit/boa-noite-v5-capa.jpg` — capa v5 (ver skill `carrossel-perfume-v5`)
- `gerados/boa-noite-la-nuit/boa-noite-mitos-verdades.jpg` — card VERDADE (ver skill `mitos-verdades`)
- `gerados/boa-noite-la-nuit/QC-BOA-NOITE.md` — as 3 tentativas geradas por IA REPROVADAS (rótulo garbled, fundo não virou noite) + a alternativa aprovada: usar a foto real do ensaio.
- `ensaio-fotos/la-nuit-tresor/foto-01-9c546575.jpg` … `foto-04-629e500a.jpg` — a foto-04 (quarto à noite, luz de abajur, rótulo legível) é a referência de cena noturna real.
- `stories/validados/` (V12–V17, V25–V26, V31–V32, V35–V38) — stories de bom dia/boa noite já validadas (ver skill `stories-validados`).

### Sistema visual — os 3 formatos próprios

- **Formato A — foto full-bleed + frase (storymodel):** foto do ensaio em tela cheia (Fabiana segurando o frasco, quarto à noite, luz de abajur). Texto em serifada branca sobre a foto, na metade inferior: "Boa noite," + "da moça dos perfumes" (serifada fina) + destaque em dourado **#CBAD51** em caixa alta ("A NOITE TODA") + subfrase branca ("O abraço dura 2 segundos. O cheiro, a noite toda.") + rodapé "MAISON de MiMi". O texto nunca cobre o rosto nem o rótulo do frasco.
- **Formato B — foto full-bleed + header tweet:** mesma foto em tela cheia + no topo o header do Tweet (bolinha com a foto da Fabiana + "MAISON de MiMi / @maison.demimi", ver skill `tweet`) + embaixo a frase em serifada branca ("Tem cheiro que chega antes de você.") + assinatura dourada em itálico ("— da moça dos perfumes") + rodapé "MAISON de MiMi".
- **Formato C — 60-30-10 com paleta amostrada da foto:** a foto do ensaio (momento do spray, olhos fechados) em tela cheia com veladura + gradiente inferior; paleta amostrada da foto real — **60% bordô/vinho #682E28** (camisola de cetim), **30% creme claro #F2E8D5** (luz do abajur / texto), **10% dourado #CBAD51** (traço e assinatura). Frase: "Boa noite. O abraço dura 2 segundos. O cheiro, a noite toda." + assinatura "— da moça dos perfumes". Para outro perfume, amostrar a paleta da foto DELE — nunca copiar a paleta bordô do La Nuit.
- **Fallback — Tweet Tipo 1:** sem foto de ensaio nova, usar o story Tweet Tipo 1 (skill `tweet`): fundo em rotação (branco → preto → azul-marinho → vermelho-sangue, nunca repetir em Tweets consecutivos), bolinha com recorte da foto real do frasco, frase de boa noite + preço/ml só se o perfume estiver em estoque.
- **Tipografia:** serifada (NotoSerifDisplay) em tudo; destaque dourado em caixa alta espaçada. Ver `legendas-instagram` para os pisos de tamanho.

### Frases aprovadas (não repetir — cada noite tem a sua)

- "Boa noite, da moça dos perfumes. A NOITE TODA — o abraço dura 2 segundos. O cheiro, a noite toda."
- "Tem cheiro que chega antes de você."
- "Boa noite. O abraço dura 2 segundos. O cheiro, a noite toda."

### Como criar uma boa noite inédita

1. Escolher o perfume da noite na grade + conferir `catalogo-perfumes/CATALOGO.json` (notas, fixação, estoque) e `~/workspace/qc/POSTADOS.json` (a frase já foi usada? o perfume já teve boa noite?).
2. Foto modelo: foto do ensaio da Fabiana com o perfume (`~/workspace/qc/ensaio-fotos/`). Sem foto de ensaio nova, usar o fallback Tweet Tipo 1 — nunca gerar imagem por IA para a boa noite (as 3 tentativas do Horde reprovaram: rótulo garbled, fundo não virou noite — ver `QC-BOA-NOITE.md`).
3. Escolher o formato (A, B ou C — alternar entre as noites, nunca o mesmo em duas noites seguidas) + frase nova na voz da Fabiana.
4. Metadados da MiMi (Regra nº 3), QC (`qc_check.py --tipo story` ou `--tipo carrossel`), enviar ao dono para aprovação. Nada é publicado nem agendado sem ele aprovar.

### Legenda

Voz da Fabiana, 1ª pessoa, curta: boa noite + o que o perfume causa à noite + CTA WhatsApp ou "salva para a noite" + os 4 links (regra 12). **Sem preço** — a boa noite acolhe, não vende (mesmo em estoque, o preço fica para o Tweet Tipo 1 do fallback, nunca na arte da foto).

## 4. Regras do QC que se aplicam

- **Regras nº 0–3 do QC:** foto real do ensaio como modelo; nunca colagem (a foto é tela cheia, o texto vai por cima com gradiente — nunca a foto colada num fundo); metadados da MiMi. Ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` e na skill `qc`.
- **Regra 6:** nunca pedir "comenta X que eu te mando o link".
- **Regra 12:** os 4 links (Instagram, loja, Marketplace, Facebook) em toda postagem, nesta ordem.
- **CANCELADO — nunca usar:** o carrossel `la-nuit-tresor-boa-noite` (4 slides, "para avaliação, NÃO postar") e a imagem `boa-noite-60-30-10.jpg` com o La Nuit se o perfume da noite for outro — a paleta bordô pertence ao La Nuit.

## 5. O que NÃO fazer

- Repetir a frase, o formato ou a foto da noite anterior — conferir POSTADOS antes.
- Gerar a cena noturna por IA (rótulo garbled, fundo não vira noite — 3 reprovações documentadas).
- Preço na arte da boa noite; texto por cima do rosto da Fabiana ou do rótulo do frasco; faixa escura cortando a foto no meio (erro de script já corrigido em `gerar-variantes.py` — gradiente do rodapé com o deslocamento y0 certo).
- Usar foto de ensaio de perfume cancelado (La Nuit) para outro perfume; postar ou agendar sem o marcador de aprovação do dia (`APROVADO-AAAA-MM-DD-2200-boa-noite.txt`).

Ver também: `boa-noite-ritual` (carrossel 7 slides, formato ocasional), `tweet` (fallback Tipo 1), `stories-validados` (stories de boa noite já prontas), `carrossel-conselhos` (fotos do ensaio: inventário do que já foi postado e do que nunca foi).

## Enriquecimento operacional (13/12/2026)

### Escolher formato e frase da noite
1. Perfume da noite da grade (noturno: oriental/gourmand/oud/âmbar quando couber) + catálogo e POSTADOS: frase, formato e foto da noite anterior não voltam; alternar A/B/C, nunca o mesmo em duas noites seguidas.
2. Tem foto de ensaio nova da Fabiana com esse perfume? Formato A (full-bleed+frase), B (header tweet) ou C (60-30-10 com paleta amostrada DA foto dele — bordô #682E28 é do La Nuit, nunca copiar para outro). Sem foto nova: fallback Tweet Tipo 1 na rotação de fundos (`tweet-fundo-fixo` §2), preço/ml só em estoque.
3. Frase nova voz Fabiana, gancho história/prova/segredo (`ganchos-virais` §4.2), texto sem cobrir rosto nem rótulo, gradiente só no rodapé. Sem preço na arte da foto: boa noite acolhe, não vende.
4. Recompor story 1080x1920 com crop de cobertura full-bleed (sem colagem/blur), metadados MiMi, `qc_check.py --tipo story`, marcador `APROVADO-AAAA-MM-DD-2200-boa-noite.txt` ou semana aprovada — um caminho só, nunca agendar E deixar marcador (duplicado).
5. Legenda curta 1ª pessoa + CTA WhatsApp/"salva para a noite" + 4 links; registrar frase/formato/foto no POSTADOS.

### Erros registrados
- Gerar cena noturna por IA: 3 reprovações (rótulo garbled, fundo não virou noite) — foto real do ensaio ou fallback Tweet.
- Carrossel La Nuit cancelado (01/12): nunca postar; ritual 7 slides é `boa-noite-ritual`, formato ocasional, não o slot diário.
- Faixa escura cortando a foto no meio; repetir "o abraço dura 2 segundos" como frase de toda noite.

### Aceite
Formato/frase/foto inéditos na sequência, QC 0 falhas, aprovação registrada, POSTADOS atualizado.

### Storymodel — inventário (busca 13/12/2026)
A prancha original do storymodel (lote La Nuit 30/11) nunca chegou ao workspace nem ao Drive; o modelo vive nos slides de `qc/carrossel/la-nuit-tresor-boa-noite/` e na peça recriada `qc/gerados/boa-noite-la-nuit/boa-noite-hoje-30-11-storymodel.jpg` (Formato A). Não existe storymodel do dono. Em 13/12/2026 o dono enviou duas pranchas da Fabiana, catalogadas em `qc/storymodel/` como referência aprovada (nunca apagar): ensaio vestido dourado/jardim com Tharwah Gold (painéis 1–7, 12–20; faltam 8–11; perfume fora do catálogo — referência visual, não peça de venda) e storyboard "Model Study" 20 cenas de vestido verde-azulado com rosa. Inventário completo: `qc/storymodel/INVENTARIO.md`.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
