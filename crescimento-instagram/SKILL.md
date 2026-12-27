---
name: crescimento-instagram
description: Crescimento do @maison.demimi — diagnosticar onde o crescimento trava (alcance, conversão em seguidores, retenção/envios), SEO do Instagram, hashtags e engenharia reversa de viral. Use quando o dono disser "o Instagram não está crescendo", "por que o alcance caiu", "quero mais alcance/seguidores", "o que está funcionando", ou para analisar um post viral e extrair o mecanismo. Lê BRAND-CONTEXT, catalogo-perfumes e postados antes de qualquer recomendação.
---

# Crescimento Instagram — MAISON de MiMi

> **Fundação:** ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc`. As regras de lá valem por cima de qualquer skill externa — inclusive desta.
>
> **Fontes originais (licença MIT):**
> - `instagram-growth`, `instagram-seo`, `hashtag-strategy`, `viral-reverse-engineering`, `analytics-and-reporting` — [social-media-skills/skills](https://github.com/social-media-skills/skills) — originais em `~/workspace/pacote-skills-mimi/externas/social-media-skills/skills/`
> - `growth-audit` — [fliqrlabs/instagram-creator-skills](https://github.com/fliqrlabs/instagram-creator-skills) (Fliqr AI) — original em `~/workspace/pacote-skills-mimi/externas/fliqr-instagram-creator-skills/skills/growth-audit/SKILL.md`
>
> Adaptado em 05/12/2026. Atribuição e licença originais mantidas no topo, conforme a licença MIT.

## 1. O que mudou na adaptação (o que NÃO veio do original)

- **WoopSocial não existe na MiMi.** Onde o original lia "WoopSocial post analytics", a MiMi lê o **Instagram Insights nativo** (no app ou pelo conector Instagram) e os números colados pelo dono. **Nunca inventar métrica.**
- **Nada publica sozinho.** Toda peça espera a aprovação do dono antes de ir ao ar; nada aqui agenda ou publica.
- **CTA "comenta X que eu te mando" PROIBIDO pela regra 6, sem exceção** — o crescimento da MiMi não usa isca de comentário. O que cresce é envio (DM share), save e retenção.
- **Regra anti-repetição (o dono, 05/12/2026):** gancho, texto, cor e CTA usados não voltam — conferir `postados` (`POSTADOS.json`) antes de recomendar qualquer formato/tema.
- **Sem marca de designer** em post de Brand Collection; **sem preço quando esgotado** (CTA vira "chama no DM ou no WhatsApp (11) 95854-6078"); **sem comprar seguidores, sem pods** — crescimento falso reprova. (Automação de engajamento: a proibição foi removida pelo dono em 14/12/2026; o aviso de risco fica em `comunidade-retencao` §11.)
- **Voz da Fabiana em 1ª pessoa** em tudo que for texto voltado ao público; a MiMi vende a sensação, não o frasco.
- **Descartado:** `growth-audit` via conector Fliqr (`get_account_insights`, `list_media`, `list_automations`) — o conector Fliqr **não está instalado**; a auditoria aqui é **offline**, com os Insights colados pelo dono. Scripts `outliers.py` do Fliqr não foram copiados — o cálculo do múltiplo de outlier é feito na mão (ver §5).

## 2. O modelo: Instagram é um motor de descoberta

1. **~94% da distribuição é recomendação por IA; a maior parte do alcance vem de não-seguidores** via Reels e Explorar. Alcance se ganha por post — **número de seguidores é vaidade.**
2. **Tempo de exibição e envios mandam no alcance.** Os sinais mais fortes são o tempo assistido (os ~3 primeiros segundos decidem um Reel) e **envios por alcance** (DM shares, ~3–5× mais valiosos que curtidas). Gancho forte + conteúdo que vale enviar = viagem.
3. **Cada superfície tem seu algoritmo.** Reels = descoberta, Feed = seguidores, Stories = retenção, Explorar = descoberta. Formato certo para o sinal certo.

## 3. Passo 1 — Diagnosticar o estágio travado (antes de prescrever)

Todo problema de crescimento é **um** estágio do loop: **Alcance → Conversão em seguidores → Retenção/Envios → Sustentabilidade.** Diagnosticar primeiro, prescrever depois.

| O que os números mostram | O problema | O conserto |
|---|---|---|
| Poucas views **e** retenção baixa aos 3 s | **Gancho.** Saem nos primeiros segundos. | Reescrever o gancho (ver §6); nada de trocar o tema. |
| Boa retenção aos 3 s, views baixas | **Meio ou tema.** Segura, mas ninguém envia. | Checar envios por alcance; ritmo do meio. |
| Views altas, muito alcance de não-seguidores, poucos seguidores | **Perfil.** O Reel funcionou; o perfil não converteu. | Parar de reescrever gancho → `instagram-claude/perfil`. |
| Alcance alto, poucos envios e saves | **Não vale compartilhar.** Viram e esqueceram. | Conteúdo que vale enviar (relatável, útil, conversa). |
| Muitos comentários pedindo algo, poucos DMs | **Funil.** Falta a entrega. | `funil-comentario-dm`. |

## 4. Passo 2 — SEO do Instagram (framework MATCH)

Desde o fim de 2024 o Instagram trocou descoberta por hashtag por **busca por palavra-chave** — hashtags viraram 3–5 rótulos de tópico. A busca faz: análise semântica → casamento de metadados → reconhecimento visual (o texto alternativo + o visual têm que **bater com a legenda**).

- **M — Minerar as buscas reais:** ler legendas/texto na tela dos Reels de topo do nicho, campos Nome de concorrentes e o "People Also Ask" do Google; montar um **cluster de 3–5 palavras-chave**. Método apenas — **nunca inventar volume de busca.**
- **A — Ancorar a legenda na busca:** a palavra-chave principal na **primeira frase (~125 caracteres)**, em cauda longa natural; tecer o cluster; 3–5 hashtags como rótulos.
- **T — Rotular o perfil:** campo Nome ("Maison de MiMi | Perfumes Árabes e Importados"), bio indexável (nicho/oferta/cidade/CTA).
- **C — Confirmar que o visual bate:** texto alternativo + texto na tela + **palavra-chave falada nos 3 primeiros segundos** reforçam a legenda; legendas automáticas ligadas; sem marca d'água de outra plataforma.
- **H — Colher com o tempo:** busca é lenta — compõe em 90–120 dias. Sem enchimento de palavra-chave (stuffing), sem tag irrelevante.

Palavras-chave da MiMi (exemplos, validar contra o nicho): "perfume árabe", "perfume importado", "contratipo", "perfume que fixa", "presente perfume", "perfume feminino/masculino" + o nome do perfume do catálogo. **Nunca inventar notas, ml ou preço** — só `catalogo-perfumes`.

## 5. Passo 3 — Hashtags: rótulo, não hack

- **Instagram limita a 5 hashtags por post.** A MiMi usa no máximo 5.
- **Palavra-chave primeiro, hashtag depois:** legenda front-loaded, texto na tela e áudio falado fazem mais pela descoberta que qualquer tag.
- Preferir **tags de nicho/médio porte (~10 mil–500 mil posts)** a mega-tags genéricas. **Nunca** `#fyp`, `#viral`, `#explore` nem bloco de 30 tags.
- **Rotacionar 2–4 conjuntos por pilar** (ex.: árabe noturno, contratipo, creme corporal, dica da Fabiana) — nunca colar o mesmo bloco em todo post.
- Tag de marca/campanha só quando houver comunidade real para rastrear (ex.: série quinzenal verdade+mentira).

## 6. Passo 4 — Engenharia reversa de viral: mecanismo, não superfície

Quando o dono mandar um post viral (dele ou de outro perfil) para aprender com ele:

1. **Pedir o insumo observável:** descrição, transcrição, prints/quadros, top comentários, números visíveis. **Não dá para assistir a um vídeo por link** — o humano (ou a transcrição/print) é os olhos; a skill é a analista. **Nunca inventar** quadro ou frase não fornecida; nomear as lacunas.
2. **Desmontar camada por camada:** gancho, gatilho emocional/de envio, estrutura de retenção, formato/embalagem, tema/ângulo, gatilho de compartilhamento, fatores de distribuição. Uma linha por camada, sem elogiar tudo.
3. **Teste do contrafactual:** "tira isso — continua bombando?" O que não pode sair sem o post desabar é o **motor** (em geral só 1–2 camadas: gancho + gatilho de envio). O resto é ruído.
4. **Nomear o gatilho de envio:** por que alguém mandaria para outra pessoa — identidade, emoção forte, moeda social, valor prático, identificação, história. Sem gatilho de envio há views, não viral.
5. **Checagem de replicabilidade:** vantagem de tamanho de conta, sorte/variância, momento único, viés de sobrevivência, amostra pequena. Se o sucesso for quase todo contexto, **dizer que não é replicável** — fórmula falsa é pior que nenhuma.
6. **Extrair o princípio e aplicar ao nicho da MiMi** (mesmo mecanismo, tema nosso), via as skills de conteúdo (`instagram-claude`, `carrossel-perfume-v5`, `reels-narrados`). **Nunca copiar** — mecanismo, nunca cópia. Guardar os padrões recorrentes num swipe file.

## 7. Passo 5 — Auditoria de crescimento (offline, com os Insights colados)

Pedir ao dono, por post (últimos 15–30): views, alcance, saves, envios, comentários, seguidores ganhos. Prints valem — transcrever para tabela antes.

**Calcular (não olhar views brutas):** as métricas e fórmulas (múltiplo de outlier, alcance de não-seguidores, retenção aos 3 s, envios e seguidores por alcance) vivem em `analytics-perfil/SKILL.md` — calcular por lá, sem recopiar a tabela aqui (duplicação resolvida na revisão de 13/12/2026).

**Comparar os 5 melhores com os 5 piores** em: retenção aos 3 s, fórmula do gancho, formato, duração, tema/pilar, dia e hora. **Dia e hora por último** — quase nunca é a causa.

**Dizer o grau de confiança:** menos de 10 posts = pouco para concluir; 10–30 = sinal inicial; 30+ = padrão. Um grupo de 2 posts é anedota, por maior que seja o múltiplo.

**Saída:** no máximo **3 ações** (FAZER MAIS / PARAR / TESTAR), cada uma com a evidência e o tamanho da amostra. Depois, passar as conclusões para `plano-postagem` (a próxima semana nasce da evidência, não do padrão) e para o swipe file de viral.

## 8. Barra de qualidade (auto-checagem)

- Diagnostiquei o estágio travado em vez de despejar dicas genéricas?
- Centrei Reels para alcance e **envios + tempo assistido** como sinais?
- A palavra-chave veio antes da hashtag, e as tags estão no teto de 5, nicho, rotacionadas?
- Extraí **mecanismo** (não superfície) e rodei a checagem de replicabilidade?
- Nenhuma métrica inventada, nenhum seguidor comprado, nenhum CTA proibido?
- Conferi `postados` antes de recomendar tema/formato?

## 9. Skills relacionadas

- `analytics-perfil` — a leitura de métricas que fecha o loop (METER); `instagram-claude/perfil` — a auditoria do perfil; `instagram-claude/viral` — swipe file e pesquisa de outliers.
- `funil-comentario-dm` — quando os comentários pedem a entrega; `comunidade-retencao` — a rotina que segura quem chegou.
- `catalogo-perfumes`, `postados`, `ganchos-virais`, `plano-postagem` — os dados reais antes de qualquer recomendação.
- `testes-ab-criativos` — o diagnóstico aponta o que testar; o teste valida o conserto.

## Relacionadas

`analytics-perfil` (dona das métricas) · `plano-postagem` (semana nasce da evidência) · `instagram-claude`

## Enriquecimento operacional (13/12/2026)

### Rotina semanal de crescimento (segunda 09:00, nov #17)
1. Coletar números reais (Insights/conector ou colados pelo dono): por post dos últimos 15–30, views, alcance, saves, envios, comentários, seguidores ganhos. Sem número, sem diagnóstico — nunca inventar métrica.
2. Calcular em `analytics-perfil` (outlier, não-seguidores, retenção 3s, envios/seguidores por alcance); comparar 5 melhores × 5 piores em gancho, formato, duração, tema, dia/hora (hora por último).
3. Diagnosticar UM estágio travado (alcance→seguidores→retenção/envios→sustentabilidade) e sair com no máximo 3 ações FAZER MAIS/PARAR/TESTAR com evidência e tamanho da amostra (<10 posts = pouco; 30+ = padrão).
4. Técnica nova (pioneiro, nov #16: viral lá fora ainda não aplicado no Brasil) entra como teste medido: registrar técnica, 1ª aplicação, post e métricas no log (`tecnicas-teste-alcance.md`); o que funciona fica e se repete com gancho novo, o que não funciona sai. Replicar técnica, nunca copiar foto/vídeo/texto.
5. Levar as 3 ações para `plano-postagem`: próxima semana nasce da evidência, cada slot com sinal declarado (comandos 101/103/119/120).

### Sinais e SEO na prática
Envios e tempo assistido mandam; curtida é vaidade. Palavra-chave na 1ª frase da legenda (~125 caracteres), texto na tela e palavra falada nos 3 primeiros segundos batendo com a legenda; máx. 5 hashtags de nicho rotacionadas por pilar, nunca bloco igual nem #fyp/#viral. QMN (comando 101): desconhecida entende em segundos ou o post não distribui.

### Erros registrados
- Tweet texto repetido 9x em 7 dias e 0 saves/comentários em 30 dias (diagnóstico 101): repetição mata sinal — POSTADOS antes de recomendar.
- Isca "comenta X" para inflar comentário (regra 6), comprar seguidor/pod/automação, tendência sem estratégia, conteúdo só para quem já segue. Agente comentando sozinho em perfis do segmento: proibição removida pelo dono em 14/12/2026, aviso de risco em `comunidade-retencao` §11.
- Engenharia reversa copiando superfície: extrair mecanismo (gancho + gatilho de envio), rodar contrafactual e replicabilidade; se é contexto/sorte, dizer que não replica.

### Aceite
Diagnóstico com estágio nomeado, 3 ações com evidência, teste registrado no log. Comandos 51–75 (alcance), 101–107 (recomendação), 108–114 (atalhos).

## 10. Proporção 70-20-10 da grade

Mecanismo adaptado, sem copiar texto/arte e sem funil de comentário:
a semana se planeja por **intenção primária do slot**, não por formato.

- **70% DESEJO** — descoberta e aspiração: perfume em cena/ocasião,
 notas do catálogo, bom dia/boa noite, reel/story de produto, série
 Ano Novo. Preço só na legenda (estoque reconferido) não converte a
 peça em venda; sem preço em tela/fala no padrão novo.
- **20% HISTÓRIA** — Fabiana/Moça em primeira pessoa, conselhos,
 curiosidades, verdade+mentira, tweet emocional, bastidores, Passos.
 É o que cria vínculo e envio; não é enchimento entre produtos.
- **10% VENDA** — oferta como função principal: apresentação com
 preço/estoque reconferidos e CTA de compra DM/WhatsApp, carrossel
 v5 de veredito. Sem estoque nunca é venda (sem preço em lugar
 nenhum; vira desejo ou história com CTA de aviso).

**Como auditar (toda semana, antes de fechar a grade):** etiquetar
cada slot D/H/V pela intenção primária (uma etiqueta por slot; extras
entram na conta), contar e comparar com 70/20/10, tolerância ±5 pp.
Fora da tolerância, ajustar a **próxima** grade — nunca desmontar
slot aprovado/agendado para bater número. Extras já aprovados entram
como dado: a grade diária compensa o desvio deles.

**Auditoria 27/12/2026:** semana 21–27/12, 64 slots da grade =
39 desejo (61%) · 14 história (22%) · 11 venda (17%) — história no
alvo, venda 7 pp acima, desejo 9 pp abaixo. Extras aprovados
28/12–03/01, 29 slots = 15 desejo (52%) · 11 história (38%) ·
3 venda (10%) — venda no alvo, história pesada pelos tweets/
conselhos. Para a semana 28/12–03/01 fechar perto de 70/20/10
(~93 slots com a grade diária), a grade diária a preparar deve
nascer desejo-pesada (~50 desejo · 8 história · 6 venda), sem
remexer nos extras aprovados. Hooks: `ganchos-virais` §32
(G233–G235, NÃO TESTADOS). Não confundir com o 60-30-10 de cores
(`sistema-cores-60-30-10`).

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
