---
name: analytics-perfil
description: Analytics do @maison.demimi — transformar métricas coladas em decisões: framework METER, cortar vanity metrics, auditoria de posts (múltiplo de outlier, retenção aos 3 s, envios por alcance) e relatório que termina em 3 recomendações. Use quando o dono disser "lê meus analytics", "o que está funcionando", "por que esse flopou", "relatório do mês" ou colar prints do Insights. Nada é inventado; o que falta é sinalizado como lacuna.
---

# Analytics do Perfil — MAISON de MiMi

> **Fundação:** ler primeiro `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` e a skill `qc`. As regras de lá valem por cima de qualquer skill externa — inclusive desta.
>
> **Fontes originais (licença MIT):**
> - `analytics-and-reporting` — [social-media-skills/skills](https://github.com/social-media-skills/skills) — original em `~/workspace/pacote-skills-mimi/externas/social-media-skills/skills/analytics-and-reporting/SKILL.md`
> - `ig-audit` — [instagram-agent-skill](https://github.com/social-media-skills/skills) — original em `~/workspace/pacote-skills-mimi/externas/instagram-agent-skill/skills/ig-audit/SKILL.md` — **já adaptado em `instagram-claude/perfil`** (a auditoria do perfil vive lá; esta skill não a duplica)
>
> Adaptado em 05/12/2026. Atribuição e licença originais mantidas no topo, conforme a licença MIT.

## 1. O que mudou na adaptação (o que NÃO veio do original)

- **WoopSocial não existe na MiMi.** Onde o original lia "WoopSocial post", a MiMi lê o **Instagram Insights nativo** (no app ou pelo conector Instagram) e os números **colados pelo dono**. Prints valem — transcrever para tabela antes de analisar.
- **Nada é inventado, estimado-como-fato, inflado ou escolhido a dedo.** Número que falta é **lacuna sinalizada**, não zero. Citar a fonte nativa de cada número.
- **A auditoria de perfil (`ig-audit`) já vive em `instagram-claude/perfil`.** Esta skill é a leitura de **métricas de posts** (METER + outlier + retenção); quando o diagnóstico apontar perfil, encaminhar para `instagram-claude/perfil` — não duplicar.
- **O `growth-audit` do Fliqr (conector ao vivo) já foi adaptado em `crescimento-instagram` §7** (versão offline). Esta skill é a camada de medição que alimenta aquela auditoria.
- **Sem marca de designer; sem preço quando esgotado; regra anti-repetição** — o relatório nunca recomenda repetir gancho, texto, cor ou CTA já usados (conferir `postados`).
- **Descartado:** qualquer ferramenta paga de analytics e qualquer "dashboard" externo; metas de vaidade (seguidores, impressões, curtidas) como KPI; e a promessa de atribuição exata — a atribuição subestima em ~30–50% e é direcional.

## 2. O ponto de vista: medir o que muda a decisão

A maioria dos relatórios se afoga em **métricas de vaidade** (seguidores, impressões, curtidas) — fáceis de inflar e que não mudam nada. Só ~4–6 KPIs se correlacionam com receita. Acompanhar o **sinal** que mapeia para o objetivo (saves, envios, tempo assistido/retenção, taxa de engajamento por alcance, taxa de crescimento de seguidores, CTR, conversões), comparar com a própria tendência, e **terminar cada leitura com uma decisão.** Métrica que não muda a ação da próxima semana é diagnóstico, não KPI.

## 3. O framework: METER

- **M — Mapear métricas para objetivos:** cada objetivo → 1 KPI primário + ~2 de apoio; fixar a janela de medição; 3–5 métricas que importam, não 20+.
- **E — Extrair:** ler do **Instagram Insights nativo** (ou do conector Instagram) e dos números colados pelo dono. Campo que falta é lacuna — **sinalizar, não inventar.**
- **T — Cortar até o sinal:** tirar vaidade; ficar com saves/envios/tempo assistido/engajamento-por-alcance/taxa de crescimento/CTR/conversões; usar o **sinal específico da plataforma** (no IG: saves; envios valem mais que curtidas).
- **E — Avaliar com honestidade:** comparar com a **própria tendência**; correlação ≠ causa; amostra pequena mente; atribuição subestima ~30–50%.
- **R — Reportar e reciclar:** resultados primeiro → explicação → **exatamente 3 recomendações**; pulso semanal / tendências mensais / estratégia trimestral; alimentar o loop (reciclagem de vencedores, testes, estratégia).

### Matriz métrica → objetivo (MiMi)

| Objetivo | KPI primário | Apoio |
|---|---|---|
| Alcance/descoberta | Alcance de não-seguidores | Envios por alcance, retenção aos 3 s |
| Conversão em seguidores | Seguidores por alcance | Visitas ao perfil, cliques no link |
| Retenção/comunidade | Saves por alcance | Comentários com profundidade, respostas a DMs |
| Venda | Cliques no link / conversas iniciadas na DM | Pedidos no WhatsApp (11) 95854-6078, uso de cupom |

## 4. O que medir de verdade (por post)

Views brutas são o número menos útil da página — são função de quantos já seguem a conta. Calcular e mostrar o cálculo:

| Métrica | Como | O que diz |
|---|---|---|
| **Múltiplo de outlier** | views / mediana de views da conta | se foi um acerto real ou um dia normal |
| **Alcance de não-seguidores** | % do alcance de quem não segue | se viajou ou só alcançou quem já segue |
| **Retenção aos 3 s** | quem ficou aos 3 s / quem começou (100% − taxa de pulo) | a nota real do gancho |
| **Tempo médio assistido** | direto do Insights | se o meio funcionou |
| **Envios por alcance** | envios / alcance | o sinal único mais forte — um envio é alguém assinando |
| **Seguidores por alcance** | seguidores / alcance | se o perfil converteu a atenção |

**A distinção que economiza meses:** Reel com views e sem seguidores **não é um Reel fracassado — é um problema de perfil.** Reel sem views é problema de gancho. Separar os dois antes de recomendar qualquer coisa. Alcance de não-seguidores alto + seguidores por alcance baixo → parar de reescrever gancho e ir para `instagram-claude/perfil`.

## 5. A leitura (passo a passo)

1. **Pedir o insumo:** Insights por post dos últimos 15–30 (views, alcance, interações, tempo assistido, saves, envios, seguidores ganhos, % de não-seguidores). Ou o gráfico de retenção do melhor e do pior Reel recente — **esse print vale mais que o resto junto.** Ou só os posts e as views, que bastam para uma primeira passada.
2. **Rankear por múltiplo de outlier e envios por alcance, nunca por views brutas.** Um Reel com 4 mil views e 90 envios venceu o de 60 mil views e 11 envios.
3. **Comparar os 5 melhores com os 5 piores** em: retenção aos 3 s, fórmula do gancho, formato, duração (menos de 15 s / 15–30 s / 30–60 s / mais de 60 s), tema, **se houve resposta aos comentários na primeira hora**, dia e hora. **Dia e hora por último** — quase nunca é a causa e é onde todo mundo quer que esteja.
4. **Dizer o grau de confiança, com a amostra:** menos de 10 posts = pouco para concluir (dizer isso e sugerir o que testar); 10–30 = sinal inicial; 30+ = padrão. Um grupo de 2 posts é anedota, por maior que seja o múltiplo. Conclusões que o dono não vai gostar continuam sendo conclusões — dizer com gentileza e clareza.
5. **Entregar o relatório** (formato abaixo) e passar as conclusões para `plano-postagem` (a próxima semana nasce da evidência) e para o swipe file de viral (`instagram-claude/viral`), filtrado pelas fórmulas que funcionam **nesta** conta.

### Formato do relatório

```
RELATÓRIO · @maison.demimi · últimos 30 dias vs 30 anteriores · fonte: Insights nativo

PULSO alcance X (+/-%) · seguidores +N · visitas ao perfil X · cliques no link X
TOP 5 por múltiplo de outlier (mediana de views X)
 11,2x "{gancho}" reel 24 s retenção 71% 58% não-seguidores envios 2,1%/alcance
PIOR 5 0,3x {tema} retenção 34% (3 dos 5 piores)
O QUE OS DADOS DIZEM
 1. {achado com evidência e amostra}
 2. {achado com evidência e amostra}
 3. {achado — ex.: dia da semana não mostra nada; as médias estão dentro do ruído}
FAZER MAIS / PARAR / TESTAR (exatamente 3 recomendações, cada uma com evidência)
CONFIANÇA {n} posts: {sinal inicial / padrão / pouco para concluir}
LACUNAS {métricas que faltam e de onde viriam}
```

## 6. MCPs de analytics — só documentação (nada instalado)

Leitura ao vivo de Insights por MCP é uma **opção documentada**, não instalada. **Nenhum MCP foi instalado, nenhum token foi salvo, nenhuma credencial existe.** Instalar qualquer um deles exige **ordem expressa do dono** e o token vai pela **entrada segura** (nunca em chat, arquivo ou variável de ambiente).

| MCP | O que é | Por que interessa | Atenção |
|---|---|---|---|
| **nelsonrogers/instagram-mcp** | Servidor MCP local, **somente leitura**, via API oficial do Instagram (app Meta próprio + token). 15 ferramentas: resumo de performance, tendências, audiência, posts, Reels, stories e comentários. | **A recomendação se um dia ligar algo:** só lê, não publica, não manda DM, não comenta — o risco é mínimo. | Projeto novo (nov/2026, poucos usuários); cada resultado informa o período exato e o fuso; o que o Instagram não fornece é reportado como lacuna, não inventado. |
| **jlbadano/ig-mcp** | Servidor MCP Python, MIT, via API oficial (conta Business/Creator). Perfil, posts e Insights, publicação e DMs. | Cobre leitura + publicação num só lugar. | **Publica e manda DM** — DMs exigem Advanced Access do Meta. Mais poder = mais risco; não é o primeiro passo. |
| **mcpware/instagram-mcp** | Reescrita em TypeScript do jlbadano (MIT, `npx /instagram-mcp`). Conta Business/Creator ligada a uma Página do Facebook; pessoal não suportado. Perfil, Insights, publicação (imagem, vídeo, carrossel, Reel), comentários, DMs, busca de hashtag. | Alternativa mantida ao jlbadano, com pacote npm. | Também publica e manda DM (Advanced Access para DMs); tokens de longa duração expiram em 60 dias. |

Regra de ouro se um dia ligar: **começar pelo somente-leitura** (nelsonrogers). Publicação e DM continuam pela API oficial que a MiMi já usa (`instagram-cli`) e pela resposta manual — um MCP com escrita só entra com ordem expressa do dono e com o escopo mínimo.

## 7. Barra de qualidade (auto-checagem)

- Cada métrica mapeada para um objetivo (1 primária + 2 de apoio, janela definida, 3–5 que importam)?
- Números tirados do Insights nativo ou colados pelo dono, com **fonte citada e lacunas sinalizadas** — nada inventado?
- Sinal acima de vaidade, com o sinal específico do Instagram (saves/envios)?
- Comparado com a própria tendência, com as ressalvas de causa e de amostra?
- Relatório com resultados primeiro e **exatamente 3 recomendações** que alimentam reciclagem/teste/estratégia?
- Nenhum MCP instalado, nenhum token salvo, nenhuma ferramenta paga recomendada como se existisse?

## 8. Skills relacionadas

- `crescimento-instagram` — o diagnóstico do estágio travado e a auditoria de crescimento (offline); `instagram-claude/perfil` — a auditoria do perfil (o `ig-audit` original vive lá); `instagram-claude/viral` — swipe file filtrado pelo que funciona nesta conta.
- `funil-comentario-dm` — conferir disparos contra comentários uma semana depois do funil; `comunidade-retencao` — se a rotina de respostas está aparecendo nos números; `plano-postagem` — onde as 3 recomendações viram grade.
- `testes-ab-criativos` — quando o diagnóstico aponta duas versões possíveis, o teste decide com dados.

## Relacionadas

`crescimento-instagram` (auditoria e ações) · `instagram-claude` · `plano-postagem`

## Enriquecimento operacional (13/12/2026)

**Procedimento (leitura semanal/mensal):**
1. Extrair do Insights nativo/conector ou de números colados pelo dono; transcrever print p/ tabela antes de analisar. Campo ausente = lacuna nomeada, nunca zero inventado.
2. Rankear por múltiplo de outlier (views/mediana) e envios por alcance — nunca views brutas. Comandos 105/112 (diagnóstico) e 120 (revisão por sinais) são os atalhos; o framework é o METER daqui.
3. Separar VISTO × PALPITE com amostra e confiança (<10 posts = pouco p/ concluir; 10–30 sinal inicial; 30+ padrão) e distinguir problema de gancho × problema de perfil antes de recomendar.
4. Entregar exatamente 3 recomendações (fazer mais/parar/testar) e passar p/ `plano-postagem` e backlog de `testes-ab-criativos`; conferir POSTADOS p/ não recomendar repetir gancho/texto/cor/CTA.

**Exemplo da casa (diagnóstico 101, 10/12/2026 — reusar como linha de base, não como dado atual):** 30 posts, mediana 6 views, topo 9PM v5 com 25 (gancho de momento do dia), saves = 0 e comentários = 0 na conta em 30 dias, 94,7% das views de seguidores (5,3% não-seguidores), Tweet Tipo 2 com o mesmo texto 9x/7 dias e duplicata no mesmo dia. Leitura correta: gargalo de distribuição p/ não-seguidores + saturação de texto; nenhuma promessa de "formato que gera salvamento" com saves zerados. Discrepância soma-por-post (207) × conta (4.030) registrada, não escondida. Ao transformar achado em peça, o perfume entra conferido no catálogo do dia (ex.: v5 seguinte com Libre Intense R$75/25ml — conferir catálogo), nunca pelo preço lembrado do relatório.

**Erros registrados a evitar:** ranquear por views brutas; atribuir shares da conta a posts sem dado (18 na conta, 0 nos 30 posts); concluir de n=1 (reel único, retenção 3s/skip 50%); instalar MCP/token sem ordem expressa (começar pelo somente-leitura, se um dia).

**Aceite/QC:** fonte e janela citadas em cada número, lacunas listadas, 3 recomendações com evidência, nenhuma métrica inventada ou arredondada p/ cima.

## 9. Auditoria completa do perfil em 4 passos (17/12/2026)

Método reescrito de carrossel público de designer (, 16/12/2026) que usou 4 pedidos ao Muse no próprio Instagram; sem copiar prompts nem o funil "comenta X" dele (proibido aqui). Equivalente da casa já existia em pedaços (comandos 06/07, §5, `instagram-claude/perfil`); o ganho é a rotina nomeada, mensal ou após pausa longa:

1. **Lacunas do perfil:** ler posts/Insights da conta e apontar buracos com número (dias sem postar, formato ausente, slot que some em silêncio), nunca impressão solta.
2. **Radar do nicho:** pesquisar perfis de perfumaria comparáveis, registrar posicionamento e o que adaptar sem copiar (comando 07); comentário em perfil alheio continua manual, pela lista pronta.
3. **Peça slide a slide:** escrever com a direção do dono/Fabiana, uma ideia por slide, preço/nota só do catálogo, QC 0–4.
4. **Bio e vitrine:** revisar bio, destaques e link contra a promessa da loja (4 links, WhatsApp, Bônus Social); mudança de bio só com aprovação do dono.

Aceite: relatório com lacunas numeradas, 3 recomendações (§5) e nenhuma métrica inventada; sem chave, custo ou ferramenta nova — roda com o conector Instagram já ligado.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
