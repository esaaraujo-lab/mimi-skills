---
name: carrossel-relojoaria
description: Post de perfume na página Relojoaria Store Shop (Facebook) — carrossel v5 de 4 slides 1080x1350 com gancho de relógio, redirecionando para a MAISON de MiMi. Tipo 16.
---

# Carrossel Relojoaria — MAISON de MiMi na Relojoaria Store Shop

> **CONGELADO (Elton, 15/12/2026; pausado desde 13/12/2026):** sem postagens nem crons na Relojoaria até ordem expressa de retomada. Skill mantida como registro/procedimento.

> Fundação: ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc` (`~/workspace/custom-skills/qc/SKILL.md`). As regras de lá valem por cima de qualquer skill externa. Todas as imagens enviadas pelo Elton para `~/workspace/qc/` são APROVADAS e são o padrão de referência.
>
> Tipo 16 do índice `mimi-criativos/TIPOS-POSTAGEM.md`. Criada em 02/12/2026 (P5) a partir do script `~/workspace/qc/gerados/relojoaria-ads/daily_relojoaria.py` e do plano semanal `~/workspace/goals/postagens-di-rias-na-relojoaria/files/PLANO-SEMANA-03-06-12.md`.

## 1. O que é


Um post de perfume **na página da Relojoaria Store Shop (Facebook, 28,3 mil seguidores, page_id 123302221583911)** — página de relógios, do Marlon — para converter quem curte relógio para a MAISON de MiMi. **Só perfumes vão para a Relojoaria; nada de relógio vai para a MiMi.** Um post da MiMi **não** sai automaticamente na Relojoaria: é sempre uma segunda publicação.

- **Público:** quem curte relógio — o gancho fala de relógio (peso, acabamento, detalhe, presença) e vira para o perfume.
- **Voz:** a Fabiana, a Moça dos Perfumes, em primeira pessoa ("Oi, eu sou a Fabiana, a Moça dos Perfumes. E hoje eu vim falar com quem entende de relógio.").
- **Destino do cliente:** Instagram @maison.demimi e loja fabiana.eu.org (ver o redirecionamento na legenda).
- **Comentários:** respondidos pelo **Marlon**, dono da página.


## 2. Quando usar

Quando um perfume em estoque, de alto valor, com foto real + copy, vai para a página Relojoaria Store Shop (Facebook) — 4 slots/dia (12h, 15h, 17h, 19h). Só perfumes; nada de relógio vai para a MiMi.

## 3. Como usar

### Formato


- **Post de várias fotos no Facebook (4 imagens), NÃO carrossel do Instagram.** 4 slides 1080x1350, no padrão v5 da MiMi (capa / notas / detalhe / causa) — ver a skill `carrossel-perfume-v5`.
  1. **Capa:** foto real do produto (capa v5 aprovada ou foto limpa do site), com o **gancho de relógio em 2 linhas** em Poppins Bold azul-marinho sobre bloco amarelo #FFF3C6 (técnica Edits aprovada 02/12, skill `carrossel-edits-tecnicas`).
  2. **Notas:** fundo bege liso (padrão do slide de notas do J'adore), notas do catálogo (topo/coração/fundo). Nunca foto desfocada como fundo — é colagem e reprova (Regra nº 2).
  3. **Detalhe:** recorte do frasco na foto real.
  4. **Causa:** "O QUE ELE/ELA CAUSA" + frase em 2 linhas.
- **Sem preço nos slides** — o preço fica na legenda (só quando em estoque; sem estoque, sem preço em lugar nenhum — regra 11).
- **Metadados da MiMi em todos os slides** (Regra nº 3 — ver `~/workspace/qc/REGRAS.md`), verificados no final do build.

### Ganchos de relógio


O gancho tem 2 linhas na capa + uma introdução na legenda. **Nunca repetir um gancho já usado na Relojoaria** — o script confere o tema dos itens `relojoaria-*` no POSTADOS antes de escolher. Ganchos já usados e os da fila (lista completa em `daily_relojoaria.py`, `GANCHOS`):

| Gancho (capa, 2 linhas) | Introdução da legenda |
|---|---|
| "O relógio marca a hora." / "O perfume marca a memória." | "Você sabe reconhecer um relógio bom de longe: o peso no pulso, o acabamento, o detalhe que ninguém vê de primeira, mas que faz toda a diferença. Com perfume é igual." — **usado: Royal Blend Nero, 02/12** |
| "O detalhe que" / "completa o visual." | "Um relógio bom não é o que grita. É o acabamento, o metal, o detalhe que completa o visual sem precisar de explicação. O perfume certo faz a mesma coisa: ele fecha o visual." — **usado: Asad Bourbon, 02/12** |
| "O acabamento que se vê." / "O cheiro que se sente." | "Um relógio bom se reconhece pelo acabamento: o metal, o detalhe, o peso certo no pulso. O perfume certo faz a mesma coisa — ele se percebe antes de se explicar." |
| "O peso no pulso." / "O cheiro na memória." | "Tem relógio que você sente no pulso antes mesmo de olhar as horas — o peso, o metal, o acabamento. O perfume certo tem o mesmo efeito: você sente a presença antes de ver quem chegou." |
| "Quem entende de relógio" / "entende de presença." | "Quem entende de relógio sabe: não é o tamanho que impressiona, é a presença. O perfume certo funciona do mesmo jeito — ele entra na sala antes de você." |
| "Um presente de luxo" / "para quem tem tudo." | "Tem gente que é difícil de presentear, porque já tem tudo. Para quem tem tudo, o presente certo não é mais um objeto: é uma assinatura." |
| "O relógio é precisão." / "O perfume é presença." | "Um relógio bom é precisão: cada peça no lugar, nada sobrando, nada faltando. O perfume certo é igual — cada nota no seu lugar, do primeiro borrifo até o fim do dia." |
| "Feito para durar." / "Feito para ser lembrado." | "Um relógio bom é feito para durar — e para ser lembrado. O perfume certo também: ele fica na roupa, na sala e na memória de quem estava por perto." |

Para criar um gancho novo: 2 linhas curtas, paralelismo relógio → perfume (tempo/memória, acabamento/cheiro, peso/presença, precisão/duração), sem inventar nada sobre o produto.

### Rotação — o que entra na fila


Decisão do Elton (02/12/2026): **2 peças por dia nos slots fixos de 12h e 19h, mais 2 intermediárias às 15h e 17h** (um feminino e um masculino por dia nas intermediárias). A rotação (no `daily_relojoaria.py`, função `choose_next`) é:

1. **Em estoque** (qty > 0) — sem estoque não entra.
2. **R$250+ primeiro** (preço decrescente); depois o resto em estoque.
3. **Masculino ou unissex** nos slots de 12h e 19h; as intermediárias das 15h são femininas (árabe ou BC) e as das 17h masculinas.
4. **Nunca repetir** perfume já postado na Relojoaria (ids `relojoaria-*` no POSTADOS).
5. **Só com foto real + copy preparadas** (mapas `PHOTO` e `COPY` no script). Sem foto real, pula para o próximo da fila — nunca gera imagem aleatória (Regra nº 0). Sem candidato, o script **para e diz o que falta preparar**.

Fila: canônica em `daily_relojoaria.py` (função `choose_next`, mapas `PHOTO`/`COPY`); conferir `POSTADOS.json` (217 itens) antes de escolher. Sem foto real, o perfume pula da fila; sem candidato, o script para e diz o que falta preparar.

### Slots — 4 por dia


| Slot | Tipo | Conteúdo |
|---|---|---|
| 12:00 | Rotina | Peça da rotação (em estoque, R$250+ primeiro, masculino/unissex) |
| 15:00 | Intermediário | Árabe ou BC, **feminino** |
| 17:00 | Intermediário | **Masculino** (árabe ou BC) |
| 19:00 | Rotina | Peça da rotação (em estoque, R$250+ primeiro, masculino/unissex) |

- **Plano semanal:** ver `~/workspace/goals/postagens-di-rias-na-relojoaria/files/PLANO-SEMANA-03-06-12.md` (canônico da semana 03–06/12/2026, com os buracos por falta de foto real).
- **Preparação semanal:** aos domingos 18:00 (cron `semana-relojoaria`) — plano semanal + peças da semana seguinte. Os crons diários por slot só publicam a peça já preparada do dia; **sem peça, o slot fica em silêncio**.
- **Atenção:** os crons da Relojoaria **não consultam os marcadores de aprovação** em `~/workspace/qc/aprovacoes/` (ponto cego B5 do INDICE-SISTEMA) — a trava é a peça preparada + a aprovação do Elton no momento da publicação.

### Publicação — via Business Suite


1. A peça é preparada pelo script (`daily_relojoaria.py`) numa pasta datada (`2026-12-03-1200-<slug>/`) com os 4 slides, `legenda.txt` e `NOTA.md`, e registrada no POSTADOS.json/.md como "pronto sem data". **O script NÃO publica e NÃO agenda.**
2. Publicar pelo **Business Suite**, trocando o contexto para **Relojoaria StoreShop** (portfólio relogiosimportados011).
3. No seletor "Postar em": **só a página Relojoaria StoreShop**. **Desmarcar o Instagram @relogiosimportados011** — ele não é o @maison.demimi e não deve receber o post.
4. Post de **várias fotos** (4 imagens), só no Facebook — não é carrossel do Instagram.
5. **Nunca publicar sem a aprovação do Elton no momento.**

### Peças publicadas em 02/12/2026 (referência)


- **Royal Blend Nero — R$380, 100ml Extrait de Parfum, em estoque (última unidade)** — publicado 02/12 às 16:07, só no Facebook, post de 4 fotos. Gancho: "O relógio marca a hora. O perfume marca a memória." Causa (slide 4): "Chega antes de você / e fica depois que você sai." Pasta: `~/workspace/qc/gerados/relojoaria-ads/royal-blend-nero/`.
- **Lattafa Asad Bourbon — R$375, 100ml EDP, em estoque** — publicado 02/12 às 16:10, só no Facebook, post de 4 fotos. Gancho: "O detalhe que / completa o visual." Pasta: `~/workspace/qc/gerados/relojoaria-ads/asad-bourbon/`.

### Legenda — estrutura fixa


1. Abertura da Fabiana: "Oi, eu sou a Fabiana, a Moça dos Perfumes. E hoje eu vim falar com quem entende de relógio."
2. Introdução do gancho (tabela acima).
3. O perfume: nome + superlativo + notas (saída/coração/fundo, do catálogo) + frase curta + fixação do catálogo.
4. Linha de preço: "Nome · R$X · Xml · em estoque" (+ "(última unidade)" quando qty 1). Sem estoque: sem preço — "chama no DM ou no WhatsApp (11) 95854-6078 que eu te aviso quando voltar" (a rotação só usa em estoque, mas a regra vale se o estoque mudar).
5. Redirecionamento + os 4 links da regra 12, nesta ordem (Instagram, loja, Marketplace, loja no Facebook).

**Sem CTA "comenta X" (regra 6). Sem nome de grife designer. Sem preço em slide.**

### Como criar uma peça nova


1. Pedir ao Elton: foto real do produto (sem ela, parar — Regra nº 0) e confirmar preço/ml/estoque no catálogo.
2. Adicionar o perfume nos mapas `PHOTO` (foto real verificada no disco + recorte do detalhe) e `COPY` (nome, superlativo e frase curta tirados da descrição do catálogo, causa em 2 linhas) do `daily_relojoaria.py` — nunca inventar nota, preço, ml ou fixação.
3. Rodar o script (`python3 ~/workspace/qc/gerados/relojoaria-ads/daily_relojoaria.py [--data AAAA-MM-DD] [--slot 1200|1900]`), que monta os 4 slides, escreve a legenda, verifica o EXIF MiMi e registra no POSTADOS como "pronto sem data".
4. Enviar ao Elton para aprovação. Nada é publicado sem ele aprovar — a publicação é via Business Suite, só na página Relojoaria, com @relogiosimportados011 desmarcado.

### Arquivos de referência


- Script (rotação, ganchos, EXIF, legenda, registro no POSTADOS): `~/workspace/qc/gerados/relojoaria-ads/daily_relojoaria.py`
- Builder original (2 peças de 02/12): `~/workspace/qc/gerados/relojoaria-ads/build_relojoaria_ads.py`
- Plano semanal: `~/workspace/goals/postagens-di-rias-na-relojoaria/files/PLANO-SEMANA-03-06-12.md`
- Peças prontas/publicadas: `~/workspace/qc/gerados/relojoaria-ads/` (`royal-blend-nero/`, `asad-bourbon/`, `2026-12-03-1200-al-noble-ameer/`, `2026-12-03-1500-ameerat-al-arab/`, `2026-12-03-1900-badee-al-oud-for-glory/`, `2026-12-04-1500-classique-femme/`)
## 4. Regras do QC que se aplicam


- **Regras nº 0–3 do QC:** imagem modelo, padrão J'adore, nunca colagem, metadados da MiMi — ler o texto integral em `mimi-criativos/BRAND-CONTEXT.md` (§0, §1, §9, §7/§10) e na skill `qc` antes de criar.
- Nunca inventar frasco, notas, ml, preço ou frase. Nunca publicar sem aprovação do Elton.
- **Regra 6:** nunca nome de grife designer (só o nome do perfume; marca, só as árabes — Lattafa, Al Wataniah, Afnan, Maison Alhambra, Asdaaf) e nunca o CTA "comenta X que eu te mando o link".
- **Regra 12 — os 4 links, nesta ordem, em TODA legenda:** Instagram https://www.instagram.com/maison.demimi, loja https://fabiana.eu.org, Marketplace da loja https://www.facebook.com/marketplace/profile/100008582951979/, loja no Facebook https://www.facebook.com/mimi.mimostore — mais o WhatsApp (11) 95854-6078.

## 5. O que NÃO fazer


- Foto de perfume fora do padrão J'adore, frasco distorcido/cortado, colagem (Regras nº 1 e 2).
- Gancho de relógio repetido, ou gancho que não fala de relógio.
- Preço ou ml diferente do catálogo; perfume já postado na Relojoaria; perfume sem estoque na rotação.
- Post publicado no Instagram @relogiosimportados011 ou no @maison.demimi (o destino é **só** a página Relojoaria no Facebook).
- Legenda sem os 4 links da regra 12 ou fora da ordem; legenda sem o redirecionamento para a MiMi.
- Metadado de IA ou metadados da MiMi ausentes (Regra nº 3).

## Enriquecimento operacional (13/12/2026)

### Pausa vigente e retomada — ganho desta seção é não postar por engano
1. **Pausada por ordem do Elton em 13/12/2026** ("Pausa as postagens da Relojoaria por enquanto"): crons dos slots e da preparação semanal desativados. Nada nesta skill autoriza retomar, preparar fila ou publicar — retomada só com ordem expressa dele.
2. Antes de qualquer retomada, conferir nesta ordem: login da página funcionando (o bloqueio era login rejeitado; só o Elton tem acesso), Marlon alinhado para responder comentários, fila reconferida no POSTADOS (perfume já usado lá não volta) e estoque/preço pelo slug no catálogo do dia.
3. Regra mais estrita que a MiMi continua: só em estoque entra; esgotado nunca posta aqui, nem sem preço. Gancho de relógio inédito, sem preço nos slides, preço só na legenda.
4. Publicação continua manual via Business Suite, só na página Relojoaria, Instagram @relogiosimportados011 desmarcado, aprovação do Elton no momento — crons não consultam marcadores, então peça preparada não é autorização.

### Exemplo da casa (referência histórica, não fila)
Royal Blend Nero (100ml, R$380 — conferir catálogo) e Lattafa Asad Bourbon (100ml, R$375 — conferir catálogo) foram as peças de 02/12; servem de padrão de gancho/legenda, não voltam para a fila.

### Erros a evitar
- Tratar pausa como esquecimento e reativar cron/preparação; postar no Instagram errado ou na MiMi.
- Reusar gancho/perfume, preço em slide, legenda sem redirecionamento + 4 links.

### Aceite (só na retomada ordenada)
Login provado, fila e estoque conferidos, peça QC aprovada, publicação manual aprovada no momento.
