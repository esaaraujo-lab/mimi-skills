---
name: testes-ab-criativos
display_name: Testes A/B MiMi
description: Planejar, rodar e ler testes A/B de criativos da MiMi — capa, gancho, CTA e formato de carrossel/reel — com rigor estatístico adaptado ao volume real da loja. Use quando o dono quiser saber qual versão funciona melhor, se um resultado é real ou se vale testar algo.
---

# Testes A/B de Criativos — MAISON de MiMi

Adaptado da skill `ab-testing` (marketingskills, auditada e liberada). Testes A/B no contexto da MiMi: Instagram, loja e WhatsApp — não SaaS.

## Leia primeiro

- `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` — regras 0–12 (valem por cima de tudo).
- `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json` — perfume testado precisa existir no catálogo; preço/ml/notas só os reais. Perfume esgotado: **sem preço**; CTA "chama no DM ou no WhatsApp (11) 95854-6078".
- `~/workspace/custom-skills/analytics-perfil/SKILL.md` — de onde saem os números de base (alcance, salvamentos, cliques).
- `~/workspace/custom-skills/postados/SKILL.md` — conferir o que já foi postado antes de testar (anti-repetição).

## Regras da marca no teste

- Sem nome de marca designer em criativo de Brand Collection; sem promessa de seguidor/venda; sem depoimento inventado; proibido "comenta X que eu te mando".
- As duas variantes seguem as regras do QC (foto real do produto, sem texto na imagem gerada, sem colagem). O teste varia **uma** coisa por vez — nunca o frasco, nunca a foto modelo.
- **Nenhum teste publica sozinho:** as variantes são rascunhos; o dono aprova antes de qualquer postagem.

## Antes de desenhar o teste

1. **Contexto** — o que quer melhorar? (ex.: salvamentos do carrossel, cliques no link da bio, pedidos no WhatsApp)
2. **Estado atual** — taxa de base e volume (alcance médio por post, cliques/dia na loja). Sem base, não há teste — há palpite.
3. **Restrições** — o Instagram não tem teste A/B nativo p/ feed; o teste é manual (ver "Como testar no Instagram" abaixo).

## Princípios

1. **Começar com hipótese** — no formato: "Porque [observação/dado], acreditamos que [mudança] vai causar [resultado esperado] p/ [público]. Saberemos que é verdade quando [métrica]." Sem hipótese, não é teste.
2. **Testar uma coisa só** — uma variável por teste, senão não se sabe o que funcionou.
3. **Rigor estatístico** — definir o tamanho da amostra **antes**; não espiar e parar cedo; comprometer-se com a metodologia.
4. **Medir o que importa** — métrica primária ligada ao objetivo de negócio (pedido, clique, salvamento), secundárias p/ contexto, e métricas de guarda (nada pode piorar — ex.: denúncias, unfollows).

## O que variar (criativos MiMi)

| Categoria | Exemplos |
|---|---|
| Gancho / copy | Ângulo da frase, pergunta vs. afirmação, tom (luxuoso vs. leve) |
| Capa | Foto do frasco vs. foto da Fabiana, cor de fundo (dentro do 60-30-10) |
| CTA | "chama no DM" vs. "chama no WhatsApp", posição do CTA |
| Formato | Carrossel 4:5 vs. reel 9:16, nº de slides |
| Preço | Mostrar preço no slide vs. só na legenda (só p/ perfume **em estoque**) |

## Tamanho da amostra — a realidade da MiMi

Tabela de referência (por variante, 95% de confiança, 80% de poder; lift relativo):

| Base | Lift 10% | Lift 20% | Lift 50% |
|---|---|---|---|
| 1% | 160 mil | 43 mil | 7,7 mil |
| 3% | 53 mil | 14 mil | 2,5 mil |
| 5% | 31 mil | 8,2 mil | 1,5 mil |
| 10% | 15 mil | 3,8 mil | 690 |

**Consequência prática:** a MiMi não tem volume p/ detectar lift pequeno em conversão de compra. Portanto:

- **Teste de criativo no Instagram = teste de engajamento** (salvamentos, compartilhamentos, alcance), não de venda direta. A venda é medida no agregado (pedidos no WhatsApp na semana), não por variante.
- **Só vale testar diferenças grandes** (gancho novo, capa nova, formato novo) — trocar uma palavra não é detectável.
- Se a amostra não chega nem perto do necessário, **não chamar de teste A/B**: chamar de comparação direcional, publicar a melhor versão e acompanhar. Não inventar significância.
- Calculadoras: Evan Miller (evanmiller.org/ab-testing/sample-size.html) e Optimizely.

## Como testar no Instagram (manual)

1. Postar a variante A e a variante B em dias/horários equivalentes (mesmo dia da semana, mesmo horário, semanas diferentes) — o algoritmo não permite 50/50 simultâneo no feed.
2. Manter **tudo o resto igual**: mesmo perfume, mesma legenda (salvo a variável testada), mesmos hashtags, mesmo horário.
3. Medir na mesma janela (ex.: primeiras 24h) via `analytics-perfil`.
4. Registrar no log do teste: hipótese, variantes (com as artes), números, decisão.
5. **Não parar cedo** nem trocar a variante no meio. Fator externo (feriado, post viral alheio) vai p/ o log como ressalva.

## Como testar na loja (fabiana.eu.org)

- A loja permite teste de verdade: duas versões de uma página/elemento (ex.: texto do botão, ordem dos perfumes, banner) com divisão de tráfego — usar a ferramenta de teste disponível no site ou, sem ela, alternar por período e comparar janelas iguais.
- Métrica primária: clique em "comprar" / pedido iniciado. Guardrails: taxa de erro, abandono no checkout.
- Ver também `teste-webapp` p/ garantir que as duas variantes funcionam antes de rodar.

## Análise dos resultados

1. Chegou no tamanho da amostra? Se não, o resultado é preliminar.
2. Estatisticamente significativo? (p < 0,05 no teste planejado, com intervalo de confiança). p-valor **não** é a probabilidade de o resultado ser aleatório nem de a variante vencer de novo.
3. O efeito é relevante? Comparar com a diferença mínima que vale a pena.
4. Secundárias consistentes? Guardrails piores?
5. Diferenças por segmento? (mobile vs. desktop, novos vs. recorrentes) — achado de segmento não planejado é exploratório e precisa de novo teste p/ confirmar.

| Resultado | Conclusão |
|---|---|
| Vencedor significativo | Checar tamanho do efeito e guardrails antes de adotar |
| Perdedor significativo | Manter o controle, aprender por quê |
| Sem diferença significativa | Reportar o intervalo do efeito; não estender o teste até "dar" significativo |
| Sinais mistos | Checar qualidade dos dados; marcar como exploratório |

## Programa contínuo (backlog de testes)

- Gerar hipóteses de: analytics (onde cai), pesquisa de cliente (ver `pesquisa-cliente`), comentários/DMs, testes anteriores (um "perdedor" geralmente revela um ângulo novo).
- Priorizar por ICE (Impacto + Confiança + Facilidade) / 3, de 1 a 10 cada.
- Ritmo realista p/ a MiMi: 2–4 testes por mês (não 4–8 — o volume não sustenta mais). Backlog com 10+ hipóteses.
- Vencedor vira padrão documentado: hipótese, amostra, resultado (com IC e p), por que funcionou, onde mais aplicar. Não só "implementar e esquecer".

## Documentação de cada teste

```
Hipótese: [...]
Variantes: A (controle) / B (descrição + arte)
Métrica primária: [...] | Secundárias: [...] | Guardrails: [...]
Amostra planejada: [...] por variante | Duração: [...]
Resultado: [vencedor/perdedor/inconclusivo] — primária mudou X% (IC 95%: [...], p=...)
Guardrails: [...]
Decisão: [adotar / manter controle / novo teste]
Aprendizado: [...]
```

## Erros comuns

- Testar mudança pequena demais (indetectável no volume da MiMi).
- Testar várias coisas ao mesmo tempo.
- Parar cedo ao ver um "vencedor" parcial.
- Mudar a variante no meio do teste.
- Ignorar o intervalo de confiança e só olhar o p-valor.
- Chamar comparação direcional de teste A/B.

## Limitações

- Sem teste A/B nativo no Instagram: o teste de criativo é sequencial e manual, sujeito a efeito de dia/semana — os resultados são direcionais, não prova causal forte.
- O volume da loja e do perfil não sustenta detecção de lift pequeno; testes de compra direta quase sempre serão inconclusivos — o valor está nos testes de engajamento e de página da loja.
- Não substitui `analytics-perfil` (medição) nem `copywriting` (escrita das variantes).

## Ver também / Combina com

- [analytics-perfil](../analytics-perfil/SKILL.md) — de onde saem os números de base do teste e onde se medem os resultados (alcance, salvamentos, cliques).
- [postados](../postados/SKILL.md) — conferir o que já foi postado antes de testar, para não repetir perfume, tema ou formato.
- [pesquisa-cliente](../pesquisa-cliente/SKILL.md) — fonte de hipóteses: dores, objeções e frases reais das clientes viram variantes a testar.
- [copywriting](../copywriting/SKILL.md) — escreve as variantes de copy do teste (gancho, CTA, legenda).
- [copy-anuncios](../copy-anuncios/SKILL.md) — escreve as variantes de anúncio pago que o teste compara.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — o perfume testado precisa existir no catálogo; preço, ml e notas só os reais.
- [teste-webapp](../teste-webapp/SKILL.md) — garante que as duas variantes da loja funcionam antes de rodar o teste.
- [crescimento-instagram](../crescimento-instagram/SKILL.md) — o diagnóstico de crescimento aponta o que testar (gancho, perfil, envios); o teste valida o conserto.
- [plano-postagem](../plano-postagem/SKILL.md) — as variantes vão ao ar em dias e horários equivalentes, seguindo a grade.

## Enriquecimento operacional (13/12/2026)

**Procedimento (teste que o volume sustenta):**
1. Hipótese no formato da skill, nascida de `analytics-perfil`/`pesquisa-cliente` — ex. novembro regra #17: técnica nova testa medido (seg 09:00) com log (`tecnicas-teste-alcance.md`), não no achismo.
2. Conferir base e amostra ANTES: com mediana de 6 views/post (diagnóstico 101), lift pequeno é indetectável — só diferença grande (gancho/capa/formato novos) e métrica de engajamento/sinal, não venda por variante. Sem amostra, chamar de comparação direcional.
3. Uma variável por vez; variantes passam no QC (foto real, sem texto na imagem, sem colagem) e no POSTADOS; mesmo perfume/legenda/horário, dias equivalentes, mesma janela de medição (24h).
4. Não espiar nem parar cedo; fator externo vai p/ o log como ressalva. Ler com IC, não só p-valor; segmento não planejado = exploratório.
5. Documentar no bloco da skill e registrar vencedor como padrão (onde mais aplicar) ou aprendizado do perdedor no backlog (ICE, 2–4 testes/mês).

**Exemplo da casa:** hipótese — porque o v5 fora do molde (9PM, "desliga o dia") foi o nº 1 do 101 e a fórmula "cheiro X que abraça e fica" ficou abaixo da média, testar gancho de momento do dia × gancho de sensação no mesmo formato v5, perfumes em estoque equivalentes (ex.: Libre Intense R$75/25ml × Classique Femme R$75/25ml — conferir catálogo), métrica primária views/outlier + visitas ao perfil em 24h. Declarar de antemão: direcional, não A/B estatístico.

**Erros registrados a evitar:** testar troca de uma palavra; duas variáveis juntas; parar no primeiro "vencedor" parcial; chamar comparação de teste A/B; variante com preço de esgotado ou CTA "comenta X".

**Aceite/QC:** hipótese/amostra/métrica registradas antes de postar, aprovação do dono nas duas variantes, log completo com decisão — inclusive quando inconclusivo.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
