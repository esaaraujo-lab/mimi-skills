---
name: regras-de-ouro
description: Índice ramificado de todas as regras de ouro da MAISON de MiMi — 1 linha por regra com ponteiro para a skill que detalha; ler antes de criar qualquer peça.
---

# REGRAS DE OURO — MAISON de MiMi

**Índice ramificado de todas as regras de ouro. Cada regra tem 1 linha + o ponteiro para a skill que detalha. Leia este arquivo antes de criar qualquer peça — e depois só a skill do ramo que você vai usar.**

- Criada em 05/12/2026, a pedido do dono (mesmo sistema de ramificação da skill master).
- Regra de manutenção: regra nova do dono entra aqui primeiro, com data e fonte; o detalhamento vive na skill apontada.
- Fonte única das regras 0–12: `mimi-criativos/BRAND-CONTEXT.md` — este master só indexa, não reescreve regra.

## Árvore

### 1 — QC da imagem (valem por cima de tudo)

- **Regra nº 0 (INEGOCIÁVEL)** — nunca gerar imagem aleatória; toda imagem deriva da foto real do produto; sem foto modelo, parar e avisar; nunca escrever texto na imagem gerada; imagem errada, descartar e regenerar só ela. → `qc/SKILL.md`, `mimi-criativos/BRAND-CONTEXT.md` §0.
- **Regra nº 1** — o padrão J'adore é a referência (Brand Collection No. 007, 25ml, R$70): frasco centralizado na pedra bege, fundo bege claro, pêra e jasmim, serifada, "O cheiro suave que abraça e fica". → `qc/SKILL.md`, `carrossel-perfume-v5/SKILL.md`.
- **Regra nº 2 (IMUTÁVEL)** — nunca colar a foto num fundo; o perfume tem que estar integrado à cena; colagem reprova mesmo com o frasco intacto. Foto sobre fundo desfocado da própria foto TAMBÉM é colagem ("Regra do ffmpeg"); foto menor sobre bege liso TAMBÉM é colagem, sem exceção. → `qc/SKILL.md`, `mimi-criativos/BRAND-CONTEXT.md`.
- **Regra nº 3 (INEGOCIÁVEL)** — toda imagem gerada carrega metadados MiMi (Make Xiaomi, Model 2207117BPG, Artist/Copyright/Software Maison de MiMi, ImageDescription com fabiana.eu.org, DateTime, sem GPS); nunca metadados de IA. → `qc/SKILL.md`, `mimi-criativos/BRAND-CONTEXT.md`.
- **Regra dos metadados** — imagem boa sem metadados NUNCA é descartada: corrige-se o EXIF (`qc_check.py --fix`, sem reencodar) e ela volta para o QC. → `qc/SKILL.md`.
- **Regra nº 4 — MOVIMENTO EM VÍDEO** — sem balanço e sem tremor; filme DINÂMICO (não estático); velocidade padrão 0.75x. **Exceção nomeada (ordem do dono 13/12/2026): Girl Zoom In** — zoom suave e contínuo nos detalhes/notas do perfume é permitido nesse formato (nov #15); o resto da regra segue (sem balanço, tremor ou vai-e-vem). → `stop-motion/SKILL.md`, `reels-transicoes/SKILL.md`, §7 abaixo.
- **Regra do Python** — preferir sempre geração com Python (Pillow/ffmpeg) a partir da foto real; IA de imagem só por ordem expressa do dono para aquele caso. → `qc/SKILL.md`, `prompts-mimi/SKILL.md`.
- **Toda imagem que o dono manda é APROVADA** — nunca apagar foto enviada por ele; só imagens geradas podem ser descartadas, por ordem dele. → `qc/SKILL.md`.

### 2 — Não repetir (o banco de não-repetição)

- **Regra anti-repetição (o dono, 05/12/2026 21:39)** — série/formato já postado NÃO é novo: ao reutilizar, alterar textos, ganchos, cores e CTAs. Cada post tem um gancho próprio; são 105 perfumes e NADA pode se repetir (gancho, texto ou CTA já usado não volta). Conferir POSTADOS.json antes de criar. → `mitos-verdades/SKILL.md`, `carrossel-conselhos/SKILL.md`, `postados/SKILL.md`.
- **Remover o padrão usado (o dono, 05/12/2026 20:56)** — não repetir o visual J'adore nos novos criativos; cada peça nova precisa de padrão visual novo. E viver buscando novas skills de criativos. → `novos-criativos/SKILL.md`, `formatos-pesquisados/SKILL.md`.
- **Ganchos do momento (o dono, 05/12/2026 20:55)** — o padrão é o da imagem; os ganchos têm que ser diferentes e OS DO MOMENTO (tema atual, estação, data — Natal, verão, fim de ano). Gancho repetido ou genérico reprova. → `novos-criativos/SKILL.md`, `copy-cheiro-que-fica/SKILL.md`.
- **Várias abordagens, nada óbvio (o dono, 05/12/2026 21:44)** — variar bom dia, boa noite, carrossel, posts, stories, estilos do perfil, stories tweet — com a foto da MiMi e com a foto de cada perfume. → `sistema-cores-60-30-10/SKILL.md`, `skill-master/SKILL.md`.
- **Peças de propaganda completas** — nunca apresentar/agendar um conjunto parcial sem sinalizar o que falta. → `mimi-criativos/BRAND-CONTEXT.md`.

### 3 — Cores (sistema 60-30-10)

- **Sistema 60-30-10 (o dono, 05/12/2026 21:44)** — modelo da reforma/pintura de casas: 60% dominante, 30% secundária, 10% destaque. → `sistema-cores-60-30-10/SKILL.md`.
- **Fundo azul forte escuro #1A2E5A (60%)** — base de todos os formatos novos; secundária 30% e destaque dourado #CBAD51 (10%) variam por formato. → `sistema-cores-60-30-10/SKILL.md`.
- **Bege como base está cancelado** — bege sobrevive só como secundária e no padrão J'adore explícito. Exceção registrada: o azul-marinho #2B2D4A da série 5 mentiras (tom próprio do formato). → `sistema-cores-60-30-10/SKILL.md`, `prompts-mimi/SKILL.md` §3.9.
- **Estilo 5 mentiras (o dono, 05/12/2026 21:34)** — imagens alternando fundo CLARO (bege) e fundo ESCURO (azul-marinho). → `mitos-verdades/SKILL.md`.
- **Texto legível** — corpo mínimo 40 px a 720x1280, bold, nunca nu sobre a foto (bloco #FFF3C6, contorno ou faixa); meio do quadro é só do produto; .ass em Poppins Bold 46 px. → `legendas-instagram/SKILL.md`.

### 4 — Copy (o que dizer e o que nunca dizer)

- **Regra 6 — CTA "comenta X que eu te mando" PROIBIDO, sem exceção** — usar salvar, marcar amiga ou WhatsApp. → `mimi-criativos/BRAND-CONTEXT.md`, `mitos-verdades/SKILL.md`.
- **Regra de marca** — nenhum nome de marca designer em post nenhum; só o nome do perfume (marcas árabes liberadas: Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf). → `mimi-criativos/BRAND-CONTEXT.md`.
- **Sem estoque = sem preço** — perfume sem estoque vai sem preço em lugar nenhum; CTA "chama no DM ou no WhatsApp (11) 95854-6078". Na Relojoaria: nunca postar esgotado. → `carrossel-sem-estoque/SKILL.md`, `carrossel-relojoaria/SKILL.md`.
- **Regra 12 — os 4 links, nesta ordem, em TODA postagem** — 1. instagram.com/maison.demimi · 2. fabiana.eu.org · 3. facebook.com/marketplace/profile/100008582951979/ · 4. facebook.com/mimi.mimostore. → `mimi-criativos/BRAND-CONTEXT.md`.
- **Voz da Fabiana** — dicas, verdades, mentiras e conselhos são falados por ela, em 1ª pessoa, como Moça dos Perfumes. → `mimi-criativos/BRAND-CONTEXT.md`.
- **Regras de texto (o dono, 05/12/2026)** — 1 ideia por slide; frase principal máx. 8 palavras; preço só no slide do perfume; CTA só no último slide (um só); sem jargão sem explicar em 3 palavras; ler em voz alta — se soa anúncio de shopping, reescreve. → `novos-criativos/SKILL.md`.
- **Catálogo é a fonte** — nenhuma copy afirma nota, família, preço, ml ou estoque fora do CATALOGO.json; ausente = "não informado". → `catalogo-perfumes/SKILL.md`.

### 5 — Séries (o que é o quê; não fundir)

- **VERDADES, MITOS e MENTIRAS são três séries distintas (o dono, 05/12/2026)** — aparecem separadas no master e no índice; não fundir mitos com verdades nem mentiras com mitos. → `mitos-verdades/SKILL.md`, `curiosidades-perfumes/SKILL.md`.
- **Carrossel verdade+mentira quinzenal, tipo 42 (o dono, 05/12/2026 21:54)** — semana sim, semana não, UM só carrossel 3 verdades + 3 mentiras, ganchos mais viralizados, sem repetir o já feito; ao lado das séries separadas, não no lugar delas. → `carrossel-verdade-mentira/SKILL.md`.
- **5 verdades / 5 mentiras** — séries completas de 5 + capa (+ fechamento nas mentiras); verdades reescritas 05/12 em 3 formatos; mentiras versões `-novo` validadas 05/12. → `mitos-verdades/SKILL.md`.
- **MITOS (série a criar)** — sem material próprio ainda; candidatos layering (C5.6) e validade (C6.6), aguardam aprovação do dono; nada inventado. → `mitos-verdades/SKILL.md`, `curiosidades-perfumes/SKILL.md`.
- **Conselhos tóxicos novos** — bloqueados até o dono mandar 2 fotos novas da Fabiana (slides 6 e 9 são placeholders). → `carrossel-conselhos/SKILL.md`.

### 6 — Operação (publicar, aprovar, registrar)

- **Trava de aprovação** — cada cron da MiMi só posta se existir o marcador do dia em `~/workspace/qc/aprovacoes/`; sem ele, só prepara rascunho e pede aprovação. A grade é o plano, não a aprovação. → `INDICE-SISTEMA.md` §8.
- **Anti-duplicata (11:20)** — antes de postar ao vivo, conferir POSTADOS.json: se "postado", não postar; se "agendado" com media_fbid, conferir o feed ao vivo primeiro. → `INDICE-SISTEMA.md` §11.
- **Limite da API → navegador** — quando der erro de limite (429), refazer pelo navegador (só feed; web não cria story). → `mimi-criativos/BRAND-CONTEXT.md`.
- **Stories não agendam** — `--publish-at` não funciona para stories ("Meta One Required"); stories vão pelos crons diários com marcador. → `INDICE-SISTEMA.md` §7.
- **Registrar tudo no POSTADOS.json** — depois de postar/agendar, anotar no JSON (autoritativo) + MD; o que não entra no POSTADOS some do banco de não-repetição. → `postados/SKILL.md`.
- **Loja fora do ar** — se fabiana.eu.org der 404, o conserto é no hosting do dono; a Muse não conserta daqui; usar o catálogo da última coleta (08/12/2026 10:13 UTC). → `catalogo-perfumes/SKILL.md`.
- **Backup no Drive** — toda skill nova e toda alteração em skill/agente/script é espelhada no Drive (pasta "Muse") com `sync_repo.sh` (espelho como repositório, sem zip); **zip de backup APOSENTADO (o dono, 15/12/2026)** — `sync_drive.sh`/`build_backup.sh` substituídos em 06/12/2026, só referência, não usar. Nunca senhas/tokens no backup. → `INDICE-SISTEMA.md` §12.

### 7 — Beleza da imagem (recuperado de novembro/2026, ordem do dono 13/12)

Fonte: regras de ouro de novembro (`qc/arquivo-novembro-2026/docs/Planos/regras-de-ouro-maison-de-mimi.md`), importadas da pasta Muse.ai do Drive. Valem JUNTO com as Regras 0–4, sem rebaixá-las.

- **Vender a sensação, não o frasco (nov #1)** — o gancho e a imagem vendem a sensação e a impressão que o perfume deixa; o frasco aparece como prova, nunca como argumento principal. → `copy-cheiro-que-fica/SKILL.md`, `mimi-criativos/SKILL.md`.
- **Photo dump atmosférico (nov #11)** — carrossel 7–10 slides estilo câmera: foto real do produto + fotos atmosféricas dos ingredientes/notas + detalhe + cartão de engajamento + gancho, 4:5, pouco texto na imagem. Atmosférica só de banco gratuito (Pexels/Unsplash/Openverse) ou gerada a partir da foto do produto; nunca substitui o frasco (Regra nº 0) e leva metadados MiMi (Regra nº 3). → `busca-imagens-banco/SKILL.md`, `master-criacao-imagem/SKILL.md`.
- **Aesthetic Carousel (nov #15)** — sequência visual intencional, não slides aleatórios: paleta e luz conversam de slide pra slide. Evitar carrossel e frase motivacional genérica. → `master-criacao-imagem/SKILL.md`.
- **Reel narrado padrão v2 (nov #3)** — legenda creme sem caixa preta, produto inteiro sem corte em todos os quadros, transições suaves (xfade); nunca imagem estática passada por vídeo. Convive com a Regra nº 4 (sem balanço/tremor/zoom/pan). → `reels-narrados/SKILL.md`, `legendas-instagram/SKILL.md`.
- **Girl Zoom In (nov #15) — APLICADO por ordem do dono 13/12/2026:** zoom nos detalhes/notas do perfume, suave e contínuo numa direção só, como formato permitido de vídeo (exceção nomeada à Regra nº 4, ver acima). Sem balanço, tremor ou vai-e-vem; velocidade padrão 0.75x segue. Zoom entre slides estáticos continua valendo no carrossel-5-formatos. → `edicao-video/SKILL.md`, `reels-transicoes/SKILL.md`.
- **Voz cruzada Aria/Helio (nov #14) — APLICADA por ordem do dono 13/12/2026:** nos Reels narrados, perfume masculino → voz feminina sensual (Aria); feminino → voz masculina sensual e provocante (Helio); unissex → Aria. A voz é quem sente o perfume no outro (POV do desejo) e o texto acompanha. Tom sensual e elegante, nunca vulgar. → `reels-narrados/SKILL.md`.
- **Autorização master (nov, 11/11/2026) — REATIVADA por ordem do dono 13/12/2026:** a aprovação do plano semanal (artes, legendas, produtos, horários) vale como autorização prévia de todas as postagens daquela semana, sem aprovação manual por post, até revogação. O mecanismo de marcadores segue como registro/execução (marcadores escritos na aprovação da semana); crons não mudam por esta regra. → `plano-postagem/SKILL.md`.

## Relacionadas

`qc` e `mimi-criativos/BRAND-CONTEXT.md` (fonte das regras 0–12) · `sistema-cores-60-30-10` · `plano-postagem` (autorização master)

## Enriquecimento operacional (13/12/2026 — ordem do dono: detalhe, não genérico)

### Como aplicar este índice numa peça (procedimento, não leitura decorativa)
1. Classificar a peça em UM ramo (§1 imagem, §2 repetição, §3 cores, §4 copy, §5 série, §6 operação, §7 beleza) e abrir só a skill apontada daquele ramo + `qc`. Ler o índice inteiro a cada peça é desperdício; pular o índice é como o erro entra.
2. Antes de criar, responder por escrito (no brief/roteiro, 4 linhas): foto-modelo qual é (caminho no `~/workspace/qc/`); perfume e slug do `CATALOGO.json` com estoque conferido; gancho/frase já usado? (busca no POSTADOS); paleta/fundo anterior do mesmo formato.
3. Durante: qualquer conflito entre técnica nova (externa, novembro, viral) e §1 Regras 0–4 resolve a favor das Regras 0–4 — a técnica se adapta ou sai, nunca o contrário. Exceções só as nomeadas aqui (Girl Zoom In §7; voz Aria/Helio §7; autorização master §6/§7), cada uma no seu formato, sem estender por analogia.
4. Antes de entregar: rodar o aceite da skill dona do formato + `qc_check.py` 0 falhas + legenda com os 4 links (regra 12) + registro pronto para o POSTADOS (perfume, formato, gancho, cor/fundo, slot).

### Erros registrados que este índice existe para impedir
- Duplicado ao vivo: agendar o slot E deixar o marcador de aprovação — o cron posta de novo (Narciso Pink, 12/12). Um caminho só por slot: ou agendado, ou marcador; conferir POSTADOS/feed antes de postar (§6 anti-duplicata).
- Colagem disfarçada: foto sobre fundo desfocado dela mesma ou foto menor sobre bege liso reprova igual a colar num fundo novo (Regra nº 2, §1).
- Texto dentro da imagem gerada e CTA "comenta X que eu te mando" (qualquer variação) — reprova mesmo se o resto estiver perfeito (Regras nº 0 e 6).
- Preço de esgotado vazando num slide/legenda/narração; na Relojoaria, esgotado nem posta (§4).
- Repetir o visual J'adore como template: ele é padrão de qualidade, não molde (§2) — peça nova pede padrão visual novo e gancho do momento (data/estação).

### Aceite
Peça só sai do rascunho com: foto-modelo nomeada, dado do catálogo conferido na coleta vigente, POSTADOS consultado, QC 0 falhas, aprovação do dono ou semana aprovada (autorização master). Faltando um item, declarar qual — nunca entregar parcial como se estivesse completo (§2, peças completas).

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
