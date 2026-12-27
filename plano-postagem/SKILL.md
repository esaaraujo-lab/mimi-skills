---
name: plano-postagem
description: Plano de postagem da MAISON de MiMi — melhores horários por tipo de postagem e grade semanal (carrossel, stories, reels).
---

# Plano de Postagem — MAISON de MiMi

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo — reutilizar exige textos, ganchos, cores e CTAs novos;
cada post tem gancho próprio; são 105 perfumes e nada se repete;
conferir POSTADOS.json antes de criar.


> **Loja:** MAISON de MiMi — perfumes árabes e importados
> **Instagram:** @maison.demimi · **Site:** fabiana.eu.org · **WhatsApp:** (11) 95854-6078
> **Criado em:** 30/11/2026 · **Vale para:** planejamento de dezembro/2026 em diante (revisar após 2 semanas de dados próprios)
> **Fundação:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md`, `~/workspace/qc/REGRAS.md`, `~/workspace/custom-skills/mimi-criativos/SKILL.md`, `~/workspace/custom-skills/mimi-criativos/TIPOS-POSTAGEM.md`, `~/workspace/custom-skills/catalogo-perfumes/SKILL.md`
>
> **Estrutura desta skill:** (1) **O que é** — plano de horários e grade semanal da MiMi; (2) **Quando usar** — antes de agendar qualquer post; (3) **Como usar** — §§1–2 (horários por pesquisa + grade modelo) e §3 (regra de não repetir, com o banco POSTADOS); (4) **Regras do QC que se aplicam** — ver abaixo; (5) **O que NÃO fazer** — ver abaixo.

## 4. Regras do QC que se aplicam (resumo — texto integral em `mimi-criativos/BRAND-CONTEXT.md` e `~/workspace/qc/REGRAS.md`)

- **Regras nº 0–4 do QC:** imagem modelo, padrão J'adore, nunca colagem, metadados da MiMi, imagem NÃO se movimenta em vídeo — ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` (§0, §1, §9, §7/§10) e na skill `qc` antes de criar.
- **Autorização master (novembro/2026, reativada por ordem do dono 13/12/2026):** a aprovação do plano semanal (artes, legendas, produtos e horários) vale como autorização prévia para TODAS as postagens daquela semana — feed, carrosséis, Reels e stories nos horários agendados — sem aprovação manual por post, até o dono revogar. Fonte: `qc/arquivo-novembro-2026/docs/Planos/autorizacao-master-postagens-instagram-maison-de-mimi.md`. O mecanismo de marcadores (`~/workspace/qc/aprovacoes/`) segue como registro e gatilho dos crons: marcadores escritos na aprovação da semana. Fora de semana aprovada, vale a trava: sem marcador, rascunho e pedido de aprovação. Os cartões de aprovação do sistema são permissão do dono em Configurações (Conectores → Instagram → escrita em "Permitir") — esta regra não os desliga sozinha.
- **Nunca afirmar nota, família, preço, ml ou estoque fora do catálogo** (`~/workspace/custom-skills/catalogo-perfumes/` — coleta 08/12/2026 10:13 UTC, 105 produtos). O que não está lá é "não informado". Regra 6: nunca usar nome de marca designer em post de Brand Collection; nunca pedir "comenta X que eu te mando o link".
- **Todos os horários deste plano são no horário de Brasília (-03)**, fuso da loja e da maior parte do público.

## 5. O que NÃO fazer

- Nunca agendar sem consultar o POSTADOS (repetição) nem sem reconferir preço/estoque no catálogo.
- Nunca publicar fora de semana aprovada sem aprovação do dono (autorização master cobre a semana aprovada); nunca colocar preço em perfume sem estoque.
- Nunca usar nome de grife designer em post de Brand Collection; nunca pedir "comenta X que eu te mando o link" (regra 6 — PROIBIDO).

## Como ler este plano — o que é dado e o que é sugestão

| Marca | O que significa |
|---|---|
| **[PESQUISA]** | Dado de estudo ou levantamento de 2026, com fonte citada. É média de mercado — não é dado do perfil da MiMi. |
| **[SUGESTÃO]** | Recomendação minha, cruzando a pesquisa com a rotina e o material já aprovado da loja. Não é dado verificado. |
| **[JÁ USADO — segundo encaminhamentos]** | Horário que a loja já usa, conforme os encaminhamentos recebidos. **Não foi verificado aqui** — é informação de segunda mão, registrada para não conflitar com o que já está agendado. |

---

## 1. Melhor horário para postar — o que diz a pesquisa de 2026

### 1.1 Consenso dos grandes estudos

Os dois maiores estudos de 2026 concordam no essencial: **o meio da semana (terça a quinta) e as tardes/noites concentram o melhor desempenho; o fim de semana é o período mais fraco** [PESQUISA — Hotmart, nov/2026, sintetizando Buffer e Sprout Social].

| Estudo | Base analisada | Melhores horários | Melhores dias |
|---|---|---|---|
| **Buffer** — State of Social Engagement 2026, publicado 23/09/2026 | 9,6 milhões de publicações de 200 mil+ contas, jan/2024–dez/2025 | **Quinta às 9h, quarta às 12h, quarta às 18h**; noite de 18h às 23h na maioria dos dias | Quarta, quinta e terça |
| **Sprout Social** — estudo 2026 | Quase 2 bilhões de interações em 307 mil perfis, nov/2025–fev/2026 | Segunda 14h–16h; terça 13h–19h; quarta 12h–21h; quinta 12h–14h | Segunda a quinta, com terça e quarta no topo |
| **Metricool** — Estudo do Instagram 2026, atualizado 03/11/2026 | 24.364.803 posts de 375.118 contas no mundo | **18h–21h, com pico às 20h**; pior horário: 2h–5h da madrugada | Pico de atividade todos os dias entre 18h e 21h |

### 1.2 Melhor horário por dia da semana

Cruzamento de Buffer (melhor horário + alternativas) e Sprout Social (melhor janela) [PESQUISA — Buffer, 23/09/2026; Sprout Social, nov/2025–fev/2026]:

| Dia | Buffer — melhor horário (alternativas) | Sprout — melhor janela | Metricool — melhor horário (janela forte) |
|---|---|---|---|
| **Segunda** | 19h (18h, 20h) | 14h–16h | 20h (20h–21h) |
| **Terça** | 19h (15h, 17h) | 13h–19h | 20h (19h–21h) |
| **Quarta** | 12h (18h, 8h) | 12h–21h | 20h (19h–21h) |
| **Quinta** | 9h (8h, 7h) | 12h–14h | 18h (18h–20h) |
| **Sexta** | 22h (21h, 6h) | Sem pico relevante | 20h (18h–20h) |
| **Sábado** | 21h (22h, 20h) | Menor interação da semana | 20h (18h–20h) |
| **Domingo** | 21h (22h, 20h) | Um dos piores dias | 20h (18h–20h) |

**Leitura:** quarta é o melhor dia (Buffer e Sprout concordam); sexta e sábado são os mais fracos (Buffer). A noite (18h–23h) é a janela mais forte na maioria dos dias — com uma única exceção: **quinta de manhã (7h–9h) supera a noite na Buffer**.

### 1.3 Melhor horário por tipo de conteúdo

**Os estudos de 2026 não encontraram grandes diferenças de horário entre formatos: o que pesa é quando o público está ativo** [PESQUISA — Hotmart, nov/2026, com base em Buffer e Sprout Social]. A Sprout afirma que o melhor horário para Reels é o mesmo das fotos. As recomendações por formato abaixo são, portanto, janelas de teste dentro dos picos gerais — não horários exclusivos por formato:

| Tipo (skills da MiMi) | Horário recomendado | Base [PESQUISA] |
|---|---|---|
| **Carrossel** (v5, mitos/verdades, conselhos, sem estoque, tweet emocional) | **12h–15h e 18h–20h**; melhores slots: **quarta 12h, quarta 18h, quinta 9h** | Neil Patel (nov/2026, com base na Buffer): carrosséis e fotos começam pelo almoço e fim de tarde, 12h–15h e 18h–20h. Buffer: quarta 12h e 18h e quinta 9h para carrosséis. |
| **Reels** (reels narrados, GTA) | **18h–21h** nos dias úteis, com quarta e quinta como dias mais fortes | Buffer (23/09/2026): Reels à noite, 18h–23h, quarta e quinta mais fortes. Metricool (03/11/2026): faixa 18h–21h é a mais forte para Reels; alcance médio de 37,87%. Neil Patel: 18h–21h como ponto de partida. Loggi: Reels entre 18h e 22h. |
| **Stories** (stories tweet, 5 verdades, Bruna) | **3 janelas por dia: 7h–9h, 12h–14h e 18h–21h**; melhor janela única: **11h–14h** | Metricool (03/11/2026): melhor horário para Stories é 11h–14h, todos os dias (pausa do meio-dia). Neil Patel: testar 7h–9h, 12h–14h e 18h–21h. Later (2026): 6h–8h e 19h–21h. Buffer/Hotmart: constância (1–2 Stories por dia) pesa mais que o horário exato, porque somem em 24h. |
| **Feed em geral / varejo e e-commerce** | **12h–15h e 18h–21h** | Neil Patel (nov/2026): lojas e e-commerces começam por 12h–15h e 18h–21h. |

### 1.4 O dado brasileiro — por que a noite pesa ainda mais para a MiMi

[PESQUISA — mLabs, nov/2026, com base na Pesquisa Instagram no Brasil 2026, do Opinion Box]: **no Brasil, 20% dos brasileiros acessam mais o Instagram das 18h às 20h e 27% das 20h à 0h**. Ou seja, quase metade do público brasileiro concentra o acesso à noite. Almoço e fim de tarde são faixas de teste. A mLabs também registra que os levantamentos globais de 2026 apontam **terça, quarta e quinta como o período mais forte**.

### 1.5 Divergência registrada — o estudo da Later

[PESQUISA — Later, 2026, análise de 6 milhões de posts de jan–out/2024]: aponta **5h da manhã** como melhor horário geral, carrossel terça às 5h e Reels segunda à 0h. **Este plano NÃO adota esses horários**, porque: (a) divergem de Buffer, Sprout e Metricool, que convergem para tarde/noite; (b) a Later mede engajamento global em todos os fusos, e o dado brasileiro (Opinion Box) mostra o pico à noite; (c) 5h da manhã é incompatível com a rotina de atendimento e aprovação da loja. Registrado aqui para transparência, não como recomendação.

### 1.6 Regra de validação — o dado do próprio perfil vale mais que qualquer estudo

[PESQUISA — consenso de mLabs, Hotmart, Neil Patel e Metricool, 2026]: **confirmar em "Horários mais ativos" no Instagram** (Insights → últimos 28 dias dos seguidores). Os estudos são ponto de partida; o horário ideal da MiMi é o dos seguidores da @maison.demimi. **[SUGESTÃO]** Depois de 2 semanas seguindo esta grade, comparar alcance/engajamento por horário no Insights e ajustar a grade — se o público da loja provar outro pico, o dado do perfil vence a pesquisa.

---

## 2. Grade semanal sugerida para a MiMi

**O que esta grade contém:** SÓ tipos e temas já aprovados, que existem nas skills (ver `TIPOS-POSTAGEM.md`): carrossel v5, mitos/verdades, conselhos, tweet, stories tweet, reels narrados, GTA, sem estoque. **Nenhum post novo foi inventado e nenhum perfume novo foi criado.** Quando um perfume é citado, os dados são do catálogo (coleta de 08/12/2026 10:13 UTC, 105 produtos — 0 faltas na coleta) — preço, ml e estoque devem ser reconferidos no catálogo antes de postar, porque estoque muda.

**Estrutura da semana [SUGESTÃO]:** 1 post de feed por dia (o "post do dia") + stories todos os dias. O post mais forte da semana vai para **quarta** (melhor dia) e o segundo mais forte para **quinta de manhã ou terça à noite**. Fim de semana: só stories e, no máximo, 1 post leve no domingo à noite — sexta e sábado são os dias mais fracos [PESQUISA — Buffer].

**Horários-âncora da grade [SUGESTÃO]:** feed às **12h30** (janela de almoço — quarta 12h é o melhor slot da Buffer) ou às **19h** (janela noturna — pico brasileiro); stories em **3 janelas: manhã (8h), almoço (12h30) e noite (19h–20h)**. Reels sempre à noite (**19h–20h**).

### 2.1 Grade modelo — semana tipo

| Dia | Feed (post do dia) — tipo aprovado | Horário [SUGESTÃO] | Stories do dia — tipo aprovado | Perfume/tema de exemplo (só dados do catálogo) |
|---|---|---|---|---|
| **Segunda** | Carrossel v5 por perfume — o perfume da semana, em estoque | **19h** (Buffer: melhor 19h; Sprout: 14h–16h como alternativa) | Stories tweet — 1 card de manhã (8h) + 1 à noite (19h) | bc-007 I Love J'adore — R$70, 25ml, em estoque, Floral Frutado, notas de pêra e jasmim (padrão J'adore) |
| **Terça** | Mitos e verdades — "5 mentiras" (carrossel) | **19h** (Buffer: melhor 19h; Sprout: janela 13h–19h) | Stories tweet — 1 card ao almoço (12h30) + 1 à noite (20h) | Série "5 mentiras" já aprovada no QC (série de 5 completa — Mentiras 4–5 aprovadas 02/12/2026; não inventar novos mitos) |
| **Quarta** | **Post mais forte da semana:** carrossel v5 de perfume em estoque OU GTA (carrossel) | **12h** (Buffer: melhor slot da semana; Sprout: janela 12h–21h) | Stories tweet — 1 card ao almoço (12h) + 1 à noite (20h) | bc-116 Invictus Victory Victorioso — R$70, 25ml, em estoque, Amadeirado Aquático (notas: Grapefruit/Laranja/Pimenta Rosa, Lavanda/Sálvia/Madeira, Âmbar/Almíscar/Cedro). **Não usar as imagens geradas de Invictus em `~/workspace/qc/gerados/invictus-victory-116/` — nenhuma passou no QC.** |
| **Quinta** | Tweet emocional (carrossel) OU carrossel de conselhos | **9h** (Buffer: melhor slot da semana; exceção da manhã) — alternativa: 12h30 (Sprout: 12h–14h) | Stories tweet — 1 card de manhã (9h) + 1 à noite (19h) | Tweet emocional: série 01–07/12 já aprovada no QC. Conselhos: "Conselhos Tóxicos" (10 slides, aprovado). **La Nuit Boa Noite CANCELADA pelo dono 01/12/2026 — não postar.** |
| **Sexta** | Carrossel sem estoque (Lote 1 ou 2) — sem preço em slide nem legenda | **15h30** (ver §2.2 — horário já usado pela loja; dentro da janela de tarde) | Stories tweet — 1 card ao almoço (12h30) + 1 à noite (20h) | Lote 1 (bc-001 Allure, bc-002 London Floral, bc-005 Gold 1 Million, bc-009 212 VIP) ou Lote 2 (bc-012 La Vie Est Belle, bc-021 Coco Mademoiselle, bc-022 Bolsinha de Luxo, bc-026 Irresistible). **Sem estoque = sem preço.** bc-012 tem divergência de preço/família no catálogo — usar preço da página (R$80) só se voltar ao estoque e o dono confirmar. |
| **Sábado** | Sem post de feed (dia mais fraco) — ou, se o dono quiser, 1 Reels narrado leve | **20h** se postar (Metricool: janela forte 18h–20h) | Stories tweet — 1 card à noite (20h) | Reels narrados: usar só os 9 vídeos aprovados no QC (inclui Morning Routine Qaed — usar a versão corrigida). |
| **Domingo** | Tweet emocional (carrossel leve) OU GTA (filme/clipe) | **20h** (Metricool: Reels têm melhor desempenho no domingo, média de 22.096 visualizações; Buffer: 21h como melhor, 20h como alternativa) | Stories tweet — 1 card à noite (20h) | GTA "The Luxury Experience" — só o material aprovado no QC (carrossel 4 slides, storyboard, clipes e filme; faltam slides 5–7, cenas 5–10 e batidas 5–17 — não inventar o que falta). |

### 2.2 Horários que a loja já usa — o que já está agendado (não mexer sem o dono)

Estes horários vêm dos encaminhamentos e **não foram verificados aqui** — estão registrados para que o plano não conflite com o que já está agendado:

| Horário [JÁ USADO — segundo encaminhamentos] | O que é | Status |
|---|---|---|
| **Tweets emocionais às 12h30, 01–07/12** | Carrossel tweet emocional, um por dia | Agendado. O de 01/12 está em espera — só vai ao ar se o slot do Conselhos for trocado. |
| **Carrossel "Conselhos Tóxicos" 01/12 às 12h30** | Carrossel de 10 slides, aprovado | Agendado (ocupa o slot das 12h30 de 01/12). |
| **Lote 1 sem estoque às 15h30** | bc-001 Allure 30/11, bc-002 London Floral 01/12, bc-005 Gold 1 Million 02/12, bc-009 212 VIP 03/12 (IG + FB) | Agendado. Sem preço em slide nem legenda. |
| **Royal Blend Nero 03/12 às 19h00** | Carrossel de 10 slides + 5 stories modelo tweet (IG + FB) | Agendado. R$380, 100ml Extrait de Parfum, em estoque (qty 1), já no site. |
| **Stories tweet 29/11 às 14h00, 15h30, 17h00 e 18h30** | Cards tweet em stories | Já postado em 29/11. |

**Lote 2 sem estoque** (bc-012, bc-021, bc-022, bc-026) está pronto e aprovado no QC — **CONFIRMADO: sextas às 15h30 — bc-012 04/12, bc-021 11/12, bc-022 18/12, bc-026 25/12** (decisão do dono, 01/12/2026). No bc-026, a caixa aparece cortada à direita no slide 3 (não bloqueia).

### 2.3 Regras da grade

1. **1 feed por dia, no máximo.** Dois feeds no mesmo dia canibalizam o alcance um do outro — e a loja não tem material aprovado sobrando para 2/dia (ver lacunas em `TIPOS-POSTAGEM.md`: faltam slides 5–7 de quase todas as séries).
2. **Stories todos os dias, 1–2 cards.** Constância pesa mais que horário exato [PESQUISA — Buffer/Hotmart]. Nunca deixar um dia sem stories.
3. **Quarta é o dia do post mais forte.** Não gastar o melhor perfume ou o melhor formato num sábado.
4. **Reels só à noite (19h–20h), de segunda a quinta ou domingo.** Nunca de manhã — Reels de manhã competem com o pior período do dia [PESQUISA — Buffer: manhã 6h–11h é o pior horário, exceto quinta 9h].
5. **Sem estoque nunca tem preço** — nem no slide, nem na legenda. CTA é aviso no WhatsApp (11) 95854-6078.
6. **Antes de postar qualquer perfume, reconferir preço e estoque no catálogo** (coleta de 08/12/2026 10:13 UTC — se a data estiver velha, re-coletar com `coletar_catalogo.py`). Estoque muda; um post vendendo um perfume esgotado é erro de QC.
7. **Nada vai ao ar sem aprovação do dono** — a grade agenda rascunhos, não publicações.

---

## 3. Regra de não repetir tema

### 3.1 O banco de postados

- **Referência:** `~/workspace/qc/POSTADOS.md` + `POSTADOS.json` — banco com tudo o que a loja já postou (perfume, tipo, tema, data e horário).
- **Status:** existe (217 itens no `POSTADOS.json`, `total_itens` — verificado 09/12/2026). Consultar antes de cada agendamento (§3.2) e atualizar no dia de cada post (§3.4).

### 3.2 A regra

**Antes de criar ou agendar qualquer post, consultar `~/workspace/qc/POSTADOS.md` e responder:**

1. Este perfume já foi postado neste formato? (ex.: bc-007 já saiu em carrossel v5?)
2. Este tema/série já foi postado nesta semana? (ex.: "5 mentiras" já saiu na terça?)
3. Este perfume já foi postado nos últimos 7 dias em qualquer formato?

**Se a resposta for sim a qualquer uma, não agendar igual — trocar o perfume, o formato ou a semana.** Exceções só com aprovação expressa do dono (ex.: relançar um post que performou muito bem, ou repetir um perfume esgotado que voltou ao estoque — aí o post é outro: de "sem estoque" vira "voltou").

### 3.3 O que conta como repetição

| Situação | É repetição? | O que fazer |
|---|---|---|
| Mesmo perfume, mesmo formato, dentro de 7 dias | Sim | Trocar o perfume ou esperar a próxima semana |
| Mesmo perfume, formato diferente, dentro de 7 dias | Sim, se o gancho for o mesmo | Mudar o ângulo (ex.: v5 na segunda, stories tweet do mesmo perfume só na semana seguinte) |
| Mesma série/tema na mesma semana (ex.: 2× "5 mentiras") | Sim | Uma série por semana, no máximo |
| Mesmo perfume, mesmo formato, depois de 14+ dias | Não — é reaproveitamento | Permitido, de preferência com outro gancho ou outra foto aprovada |
| Perfume esgotado que voltou ao estoque | Não — é outro post | Post de "voltou ao estoque" (v5), com preço e estoque reconferidos no catálogo |
| Tweet emocional diário (01–07/12) | Não — é série diária aprovada | A série é uma só; cada dia é um slide/tema diferente, não repetição |

### 3.4 Depois de postar

Anotar no `~/workspace/qc/POSTADOS.md`: data, horário, perfume (slug do catálogo), tipo/skill, tema e link do post. Sem esse registro a regra não funciona — o banco só vale se for atualizado no dia do post.

---

## 4. Conflitos entre a pesquisa e os horários que a loja já usa

| Horário já usado [JÁ USADO — segundo encaminhamentos] | O que a pesquisa diz [PESQUISA] | Veredito |
|---|---|---|
| **Tweets emocionais 12h30 (01–07/12)** | Quarta 12h é o melhor slot da semana (Buffer); almoço 12h–14h é janela forte para carrossel e stories (Neil Patel, Metricool). Mas 12h30 nos outros dias (seg, ter, qui, sex, sáb, dom) não é o pico do dia — o pico é à noite. | **Compatível, com ressalva.** 12h30 é uma boa janela de almoço e a série diária já está agendada — não vale remarcar. A ressalva: se a série continuar depois de 07/12, **[SUGESTÃO]** testar o tweet emocional às 19h em 2 dias da semana e comparar no Insights. |
| **Lote 1 sem estoque 15h30 (30/11–03/12)** | Terça 15h é alternativa da Buffer e a Sprout dá 13h–19h na terça — 15h30 cai bem na terça (02/12 é o bc-005). Segunda 14h–16h (Sprout) cobre 30/11 (bc-001). Mas quarta 15h30 e quinta 15h30 estão fora dos picos (quarta: 12h/18h; quinta: 9h/12h–14h). | **Parcialmente compatível.** 15h30 funciona bem seg–ter; qua–qui é janela morna. Como o Lote 1 já está agendado, manter. **Lote 2 confirmado às sextas 15:30** (04–25/12) — manter, seguindo o padrão do Lote 1. |
| **Royal Blend Nero 03/12 (quinta) às 19h00** | Buffer: quinta é a exceção — a manhã (9h) supera a noite; o melhor de quinta é 9h. Mas Sprout dá 12h–14h na quinta e Metricool dá 18h–20h como janela forte todos os dias; o dado brasileiro (Opinion Box) mostra o pico de acesso à noite (20h–0h: 27%). | **Conflito leve, manter.** É o único conflito real entre pesquisa e agenda — e ele é entre dois estudos, não entre a loja e todos os estudos. 19h está dentro da janela noturna forte (Metricool + Brasil) e é o horário de lançamento de um produto premium (R$380, 100ml, qty 1), que combina com o público noturno. Não remarcar: o post já está agendado e a divergência é entre fontes, não um erro. |
| **Stories tweet 29/11 às 14h00, 15h30, 17h00 e 18h30** | Stories: melhor janela 11h–14h (Metricool) e janelas 7h–9h / 12h–14h / 18h–21h (Neil Patel). | **Compatível.** 14h00 cai no fim da melhor janela de stories; 17h00 e 18h30 caem na janela noturna; 15h30 fica entre janelas, mas funciona como espaçamento — 4 cards espaçados ao longo da tarde/noite é melhor que 4 cards de uma vez. Nada a corrigir. |

**Resumo dos conflitos:** nenhum horário já usado pela loja está errado a ponto de justificar remarcação. O único conflito real é o Nero às 19h numa quinta (Buffer prefere quinta 9h), mas Metricool e o dado brasileiro sustentam 19h — manter como está.

---

## 5. Fontes (todas de 2026, consultadas em 30/11/2026)

1. **Buffer** — "Best Time to Post on Instagram in 2026" / "Best Time to Post on Instagram: Data from 9.6M Posts [Updated Sep 2026]", publicado 23/09/2026. Base: 9,6 milhões de posts, 200 mil+ contas, jan/2024–dez/2025. https://buffer.com/resources/when-is-the-best-time-to-post-on-instagram/ e https://buffer.com/pt/resources/melhor-horario-para-postar-no-instagram
2. **Sprout Social** — estudo 2026, via Hotmart. Base: quase 2 bilhões de interações em 307 mil perfis, nov/2025–fev/2026. Citado em https://hotmart.com/pt-br/blog/melhor-horario-para-postar-no-instagram
3. **Metricool** — "Melhor horário para postar no Instagram: por dia, Reels e Stories", Estudo do Instagram 2026, atualizado 03/11/2026. Base: 24.364.803 posts de 375.118 contas. https://metricool.com/pt/melhor-horario-para-postar-instagram/
4. **mLabs** — "Melhor horário para postar no Instagram em 2026", nov/2026, com base na **Pesquisa Instagram no Brasil 2026, do Opinion Box** (20% acessam mais das 18h às 20h; 27% das 20h à 0h). https://www.mlabs.com.br/blog/melhores-horarios-para-postar-no-instagram/
5. **Hotmart** — "Melhor horário para postar no Instagram em 2026: dias e nichos", nov/2026 (síntese Buffer + Sprout Social). https://hotmart.com/pt-br/blog/melhor-horario-para-postar-no-instagram
6. **Neil Patel** — "Melhores horários para postar no Instagram em 2026", nov/2026 (por formato e por nicho; varejo/e-commerce 12h–15h e 18h–21h). https://neilpatel.com/br/blog/melhores-horarios-para-postar-no-instagram/
7. **Later** — "Best time to post on Instagram in 2026", 2026. Base: 6 milhões de posts, jan–out/2024. Aponta 5h da manhã — divergência registrada no §1.5, não adotada. https://later.com/blog/best-time-to-post-on-instagram/
8. **Loggi** — "Qual é o melhor horário para postar no Instagram em 2026?", 2026 (Reels 18h–22h). https://www.loggi.com/conteudos/empreendedorismo/melhor-horario-para-postar-instagram/

**Fontes internas (não são pesquisa externa):** `BRAND-CONTEXT.md`, `~/workspace/qc/REGRAS.md`, `SKILL.md`, `TIPOS-POSTAGEM.md`, `~/workspace/custom-skills/catalogo-perfumes/` (coleta de 08/12/2026, 10:13 UTC), `~/workspace/qc/CATALOGO-2026-11-30.md` e os encaminhamentos com os horários já usados pela loja (§2.2). O banco `POSTADOS.json` (autoritativo, 217 itens) existe (verificado 09/12/2026).

---

## 6. Próximos passos [SUGESTÃO]

1. o dono aprova (ou ajusta) esta grade — nada aqui vai ao ar sem ele.
2. Lote 2 sem estoque confirmado (§2.2: sextas 15:30, 04–25/12) — acompanhar a execução.
3. Consultar `~/workspace/qc/POSTADOS.md` antes de cada agendamento (§3.2) e atualizá-lo no dia de cada post (§3.4).
4. Depois de 2 semanas nesta grade, conferir **Insights → Horários mais ativos** e ajustar os horários-âncora para o pico real dos seguidores da @maison.demimi (§1.6).
5. Re-coletar o catálogo antes de qualquer leva que dependa de preço/estoque (`coletar_catalogo.py`) — os dados de 03/12/2026 envelhecem rápido.
Ver também: `testes-ab-criativos` — variantes em dias/horários equivalentes, seguindo a grade.

## Enriquecimento operacional (13/12/2026)

### Grade vigente × grade modelo (não confundir)
A grade modelo das §§1–2 é pesquisa/sugestão de horários. A operação diária vigente é a dos crons: bom dia 07:20, stories/slots 09:20–19:20 a cada 2h alternando Tweet Tipo 1/2 e carrossel v5, boa noite 22:00 (America/Sao_Paulo), Relojoaria pausada até ordem do dono. Planejar semana nova é preencher ESSA grade; mudar horário de cron é decisão do dono, não do plano. Comando 103/109/119 de `comandos-muse-mimi` já nasce na grade real.

### Montar a semana (procedimento)
1. Puxar POSTADOS inteiro: perfume, formato, gancho, cor/fundo e frase usados não voltam; série/formato repetido exige textos, ganchos, cores e CTAs novos.
2. Escolher perfumes do catálogo conferindo estoque na coleta vigente: em estoque com preço; esgotado sem preço em lugar nenhum e CTA DM/WhatsApp (na Relojoaria, esgotado nem entra). Alternar árabe e Brand Collection e não repetir produto na mesma semana quando a grade permitir (nov #5, sem rebaixar anti-repetição).
3. Um sinal por slot (salvamento, compartilhamento, permanência, comentário espontâneo — Bloco 5, comando 101): utilidade salva, identificação compartilha, gancho segura. Slot sem sinal declarado é slot genérico — refazer o ângulo.
4. Apresentar o pacote completo da semana (artes, legendas, produtos, horários) para aprovação: aprovada a semana, vale a autorização master (marcadores escritos na aprovação; crons executam). Fora de semana aprovada, sem marcador = rascunho e pedido de aprovação.
5. Anti-duplicata por slot: ou agendado, ou marcador — nunca os dois (duplicado Narciso Pink 12/12). Antes de postar ao vivo, conferir POSTADOS/feed; 429 de API → navegador no feed, sem esperar um dia.
6. Depois de postar/agendar: registrar no POSTADOS.json + .md no mesmo dia (sem registro, o banco de não-repetição fura). Stories não agendam pela API (Meta One) — vão pelos crons com marcador.

### Erros a evitar
- Tratar grade mensal como aprovação; deixar slot vazio sem sinalizar; gastar o melhor perfume/formato em dia fraco sem motivo; repetir Tweet texto/fundo em slots consecutivos (rotação em `tweet-fundo-fixo` §2).
- Preço/estoque de memória ou de coleta velha; prometer aprovação única mensal que o Instagram não suporta fora da autorização master semanal.

### Aceite
Semana completa sem buraco silencioso, cada slot com perfume/formato/gancho/sinal, POSTADOS e catálogo conferidos, aprovação registrada. Revisão de técnica toda segunda 09:00 com métricas reais (nov #17, `crescimento-instagram`).

### Passos da Moça dos Perfumes — formato semanal (tipo 47, o dono 20/12/2026)
Reel tutorial animado 1x/semana, **quarta 19:20** (substitui o
reel/Tweet daquele slot), rodando as 5 variações de `edicao-video`
(4 passos · duelo sem marca designer · bastidores · sem gastar
nada · 3 sinais/3 erros) sem repetir tema nem perfume. Voz Aria
feminina pt-BR no rascunho, Fabiana clonada na final; QC 0/2/4.
Se houver apresentação na peça, foto do storymodel da Fabiana
(`~/workspace/qc/storymodel/`), texto nunca sobre o rosto.
Estreia 30/12/2026; semana 21–27/12 aprovada não muda; janeiro
gradeado no plano mensal. Ao montar a semana, reservar o slot e
registrar variação/tema/perfume no POSTADOS ao postar.
Banco de estilos E1–E9 em `edicao-video` (o dono 20/12/2026): o slot
alterna passos e outras técnicas virais (resultado primeiro, errado
✗→certo ✓, POV, linha do tempo, lista contada, layering, pergunta
real, tipografia cinética curta), narração lenta/normal/rápida.
Rotação controlada: paleta, estilo, técnica de abertura e ritmo
nunca repetem duas edições seguidas; registrar estilo/paleta/ritmo/
tema/perfume/hook no POSTADOS.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
