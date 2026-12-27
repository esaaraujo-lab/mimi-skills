---
name: publicacao-alto-volume-mimi
display_name: Publicação em Alto Volume MiMi
description: Fila espaçada e controle de cota para publicar muito no @maison.demimi sem estourar limite — diagnóstico de travamento, orçamento 24h móvel, polling de contêiner, rotas API/mobile/Business Suite e plano seguro até 30 peças/dia. Use ao planejar rajada, inundar reels ou automatizar publicação.
---

# Publicação em Alto Volume — MAISON de MiMi

Skill própria da casa, ramo Instagram/operação. Combina com [master-instagram](../master-instagram/SKILL.md), [plano-postagem](../plano-postagem/SKILL.md), [qc](../qc/SKILL.md), [batalha-muses](../batalha-muses/SKILL.md) e [assinatura-mimi](../assinatura-mimi/SKILL.md). Volume nunca baixa o piso: QC zoom 100%, foto real, estoque reconferido no slot, aprovação o dono/Fabiana e anti-duplicidade valem em qualquer cadência.

## Verdade da casa (auditoria 27/12/2026)

- O 429 da nossa rota atual é cota de **publicação do conector**: janela móvel ~24h, teto inferido **~15 publicações** (6 da véspera + 9 do dia na falha; sucessos voltaram conforme as da véspera expiraram no mesmo horário). Não reseta à meia-noite e leitura não é o gargalo.
- A cota oficial de um app Graph próprio pode ser maior (referência pública: até 50/24h), mas **não é a cota da rota que usamos hoje**. Não prometer 30–50/dia pela API atual; só muda com app próprio aprovado, token no cofre e `quota_usage` conferido ao vivo.
- Cada unidade publicada conta 1: clipe/card de story = 1, reel = 1, carrossel = 1 (qualquer nº de slides). Carrossel cheio é a peça mais barata por conteúdo.
- Fallback mobile/Business Suite **não consome** a cota do conector (provado 27/12). É a rota do volume extra; o limite que passa a valer é o de spam/comportamento da conta — espaçar continua obrigatório.

## Diagnóstico quando trava

Nesta ordem, sem retry cego:

1. **Cota real primeiro**: contar publicações das últimas 24h móveis (hoje + véspera no mesmo horário), não só as do dia. Com app Graph próprio: consultar `content_publishing_limit` (`config,quota_usage`) antes de disparar.
2. **Contêiner não processado**: publicar antes de a mídia ficar pronta falha, sobretudo reel/carrossel. Esperar o status ficar pronto (polling abaixo); erro/expirado aborta o item, não a fila.
3. **Permissão/modo do app**: app sem permissões de publicação aprovadas ou conta sem papel no app bloqueia silencioso. Sem app próprio aprovado, ficar na rota atual + fallback.
4. **Mídia inacessível**: URL precisa ser HTTPS pública direta (JPEG imagem; MP4 H.264 vídeo), sem login, sem hotlink bloqueado, sem redirecionamento estranho.
5. **Rajada**: criar muitos contêineres no mesmo segundo aciona limite de burst. Um disparo por vez, espaçado.
6. **Resultado incerto**: se a publicação pode ter saído, conferir feed/POSTADOS antes de qualquer nova tentativa. Nunca `--retries` em escrita; após 429, zero retry na API naquele slot — fallback imediato.

## Diagnóstico fino: cota, rate limit e contêiner fantasma

- **Medir antes de concluir**: `scripts/quota_check.py` (somente leitura) consulta `content_publishing_limit` com token do ambiente/cofre; sem variáveis, só imprime o modelo com placeholders `{IG_USER_ID}`/`{IG_ACCESS_TOKEN}` e não chama a rede. Token nunca em chat, argumento de comando salvo, código ou backup.
- **Rate limit ≠ cota de publicação**: erro de rajada (limite de chamadas em janela curta) pede espaçar e esperar; cota de publicação estourada pede esperar a janela móvel ou trocar de rota. Registrar código/subcódigo/id de rastreio de cada erro para distinguir — não tratar todo 429 igual.
- **Contêiner fantasma (hipótese, não fato)**: contêiner criado e não publicado pode ou não pesar em algum contador interno — não afirmar sem prova. Teste da casa: medir `quota_usage` antes de criar, depois de criar e depois de publicar 1 item controlado; só o delta medido vira regra. Enquanto não medido: não criar contêiner especulativo, não deixar filho de carrossel órfão sem registrar, e item abortado fica marcado para não recriar em rajada.
- **Polling espaçado (implementado)**: espera inicial **10s imagem / 20s vídeo-reel** antes da 1ª consulta, depois backoff 5s dobrando até 30s, máx. 15 consultas — nunca loop apertado. Pronto publica; erro/expirado aborta o item; timeout mantém o `creation_id` salvo e o retry só consulta de novo.
- **Stories em orçamento separado**: story não disputa a cota do feed na nossa operação — rota Business Suite/mobile e contagem própria no plano do dia. Se um dia story entrar por app Graph próprio, medir se consome do mesmo `quota_usage` antes de somar no orçamento; até lá, tratar como separado e não gastar cota de feed com story.

## Arquitetura da fila (regras)

- **Orçamento 24h móvel**: rota atual máx. **12 publicações API** (margem sob o teto ~15); grade tem prioridade, extra só com folga. App próprio verificado: teto de código 48, subindo por rampa medida, nunca de uma vez.
- **Cadência humana**: 1 publicação a cada **35 min** na janela ativa (~07:00–23:30 comporta ~29 disparos); nunca lote no mesmo minuto. Fila ordenada por slot, 1 item por disparo; loop dorme o espaçamento entre publicações e para em cota/rate limit.
- **Polling obrigatório**: criar contêiner → espera inicial 10s/20s → status com backoff até pronto → só então publica. Carrossel: cada filho espera ficar pronto, depois o pai, depois publica.
- **`creation_id` persistido**: salvo no ledger/D1 **antes** do polling (filhos do carrossel idem); falha definida de publish faz retry com o **mesmo** contêiner, nunca recria — é o que evita contêiner fantasma queimando cota. Publish incerto (rede caiu/sem media id) bloqueia o item até conferir feed/POSTADOS.
- **Quota antes de criar**: `content_publishing_limit` consultado antes de qualquer contêiner; teto efetivo = min(orçamento da casa, `quota_total` − reserva 2). `quota_usage` 12 com `quota_total` 50 = folga real, gargalo é orçamento/rota, não a conta.
- **Rate limit ≠ cota**: HTTP 429/code 4/32 para a fila sem retry no slot (fallback mobile/Business Suite), registrando code/subcódigo/`fbtrace_id`.
- **Anti-duplicidade**: cada item tem id único (data-slot-peça) e registro permanente do que já publicou; item publicado nunca reentra. Reserva atômica antes de publicar em fila compartilhada.
- **Rotas por custo**: API reservada ao feed (reel/carrossel = descoberta); stories e volume extra pelo Business Suite/mobile. Story multi-clipe vira 1 vídeo único ou sequência fora da API — nunca N chamadas de story.
- **Teste/correção fora da API**: mobile direto; QC antes para não gastar 2 cotas numa peça.
- **Erros registrados** com código/subcódigo/id de rastreio da resposta; item com erro sai da frente e a fila segue. Token só em variável de ambiente/secret do cofre — nunca em código, fila, chat ou backup.
- **Dry-run por padrão**: código novo nasce sem publicar; publicar exige duas chaves explícitas (dry-run desligado + permissão ligada) e aprovação da grade.

## Plano seguro até 30 peças/dia

30/dia é teto de rampa, não ponto de partida. Subir medindo: alcance somado, visitas ao perfil, DM com intenção, salvamentos, unfollow e qualquer aviso/restrição. Se DM/salvamento caírem ou surgir aviso, reduzir volume antes de baixar padrão.

| Fase | Total/dia | API (feed) | Mobile/Business Suite | Regra |
|---|---|---|---|---|
| Base atual | ~13 | até 12 | stories/extras | grade 8 + extras espaçados |
| Rampa 1 | 18–20 | até 12 | 6–8 | reaproveitar pacote aprovado com gancho/capa novos |
| Rampa 2 | 24 | até 12 | 12 | 1 peça a cada ~40 min na janela ativa |
| Teto | 30 | até 12 | 18 | só com métrica saudável por 7 dias |

Composição do teto (exemplo, sem repetir perfume/tema no dia): 8 da grade + 10 reels curtos de ângulos novos de pacotes aprovados + 6 carrosséis cheios (custo API 1 cada, dentro do orçamento) + 6 stories agrupados fora da API. Perfume qty 1 não entra em rajada: peça que zera vira DM sem produto. Extras evitam o cluster de horários pesados da véspera (janela móvel).

## Código da casa

- `scripts/publisher.py` — Python sem dependências: fila JSON, ledger SQLite anti-duplicidade/espaçamento 35 min/orçamentos feed×story/`creation_id` persistido, quota antes de criar, polling 10s/20s+backoff, rate-limit sem retry, publish incerto bloqueado, `MIMI_MEASURE_QUOTA=1` mede delta antes/depois (teste do fantasma), dry-run padrão. Fila modelo em `scripts/queue.example.json`; testes em `tests/test_publisher.py` (11).
- `cloudflare/worker.js` + `cloudflare/schema.sql` + `cloudflare/wrangler.toml.example` — Worker com Cron de despertar a cada 5 min e gate interno de 35 min/orçamento/quota (1 item/disparo), D1 como fila/registro com `creation_id`/`children_json`/`attempts`, mídia em storage público HTTPS, token como secret. Proteger ou retirar o endpoint HTTP em produção; o Cron é a rota normal.
- Placeholders claros (`IG_USER_ID`, storage público, `DATABASE_ID`); nenhum token em arquivo. Ativar publicação real é decisão do dono, com app/permissões conferidos e grade aprovada.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
