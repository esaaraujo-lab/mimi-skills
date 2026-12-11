---
name: instagram-claude-pesquisa-reels-virais
description: Pesquisar reels virais no nicho de perfume e transformar os que provaram funcionar em roteiro pronto da MiMi. Use quando for buscar reels virais, estudar o que está funcionando no nicho, extrair a fórmula de um reel ou escrever a versão MiMi de um reel que já deu certo.
---

# Pesquisa de Reels Virais — instagram-claude/pesquisa-reels-virais

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc` + `instagram-claude/viral` (pesquisa mensal por outlier). Fonte: `w-avw/instagram-viral-reels-research-claude-skill` (19 estrelas, MIT) — skill `viral-outliers`, método de **Ava Yuergens** (@personalbrandlaunch). Adaptada em 05/12/2026. **O original NÃO foi instalado** — só o método foi adaptado; nada aqui baixa, instala ou roda código de terceiros.

## 0. O que mudou na adaptação (o que NÃO veio do original)

- **Sem login, sem API paga, sem OpenCLI, sem agent-reach.** O original lê o Instagram pela sessão logada do Chrome do usuário (OpenCLI) e baixa o MP4 de cada reel. A MiMi **não** loga no Instagram por sessão de navegador nem baixa MP4 de terceiros sem necessidade: a descoberta é por `browser.search` + navegação no perfil público, e a análise é assistindo o reel (navegador/app) — frames e transcrição só quando o material já está na casa (ex.: áudio de `reels-narrados`) ou quando o Elton mandar o link/arquivo.
- **Sem `getreel.sh`, sem `transcribe.py`.** Os scripts do original não foram copiados. Transcrição local, se houver arquivo de áudio, é com faster-whisper local (mesmos parâmetros anti-corte do original — ver §3); nunca serviço pago de transcrição.
- **A versão MiMi usa perfume real do catálogo** (`catalogo-perfumes`), sem marca de designer, sem preço se esgotado, foto real do produto (Regra nº 0), metadados MiMi (Regra nº 3), fundo azul #1A2E5A + 60-30-10.
- **CTA "comenta X que eu te mando" PROIBIDO pela regra 6, sem exceção** — o original usa funil ManyChat por palavra-chave; a MiMi usa salvar / marcar uma amiga / WhatsApp (11) 95854-6078. A escada de CTA do original (§7) vale sem o degrau ManyChat.
- **Regra anti-repetição (Elton, 05/12/2026):** gancho, texto, cor e CTA usados não voltam — conferir `~/workspace/qc/POSTADOS.md` + `POSTADOS.json` e o banco `ganchos-virais` antes de escrever a versão MiMi.
- **Só leitura.** Nunca seguir, curtir, comentar, postar ou salvar na conta de ninguém. Nada publica sozinho — toda peça passa no `qc` e espera a aprovação do Elton.

## 1. O filtro — regra 5X, em dois passos, nesta ordem

> *"Outlier é o vídeo de criador pequeno a médio que rendeu muito acima da média dele. A regra 5X: 5 vezes mais views que seguidores."* — Ava Yuergens

```
FILTRO 1: views absolutas >= 700.000   (abaixo disso nunca chegou a público frio)
FILTRO 2: views >= 5x seguidores      (sem isso foi a conta que carregou, não o vídeo)
AMBOS. SEMPRE.
```

- Um reel com 3.800 views de uma conta de 700 seguidores é 5X **e é inútil** — nunca alcançou ninguém novo.
- Contas acima de 500 mil seguidores quase nunca passam no 5X: use **5x a mediana da própria conta**. Para moldes, prefira contas entre **1.000 e 100.000 seguidores** — pequenas o bastante para o vídeo ter feito o trabalho, grandes o bastante para ter chegado a público frio.
- **Cruze nichos livremente.** Um gancho de outro nicho vira molde e se adapta ao perfume. O molde viaja; o valor, não.
- Diferença para `instagram-claude/viral`: lá o corte é múltiplo sobre a **mediana da conta** (3x = sinal) e o universo é o nicho da MiMi; aqui o corte é **5X sobre seguidores + 700 mil views** e o universo é o Instagram inteiro — é a pesquisa de molde, não a pesquisa mensal.

## 2. Como achar (ferramentas da MiMi)

1. **Descoberta:** `browser.search` por tema/nicho ("reels virais perfume", "viral perfume reel", gancho, formato) + explorar o feed/página pública dos perfis no navegador. Anotar: conta, seguidores, views, link.
2. **Mediana da conta (quando o 5X não se aplica):** ler os últimos ~20 posts do perfil no navegador/`instagram-cli` e tirar a mediana de views — nunca a média (um viral distorce tudo).
3. **Priorizar:** contas dentro de ~10x do tamanho da MiMi (@maison.demimi: 133 seguidores) para cadência e tom; contas grandes só para formato.
4. Pedir também a coleção de **Salvos** do Elton — é o corpus mais rápido, já filtrado pelo gosto dele.

## 3. Assistir — o passo que nunca se pula

> **Regra nº 1 do método: nunca escreva um roteiro sem ASSISTIR e OUVIR o outlier.** A legenda não é o roteiro. Escrever a partir da legenda é o erro mais caro que existe.

- **Mínimo 6 frames** espalhados pelo vídeo inteiro (10–12 se tiver cortes rápidos ou texto mudando). **Um frame mente.**
- **Transcrever o áudio** — sem isso você não assistiu. Um reel pode ter legenda longa e ser um vídeo mudo com uma frase só. Se houver arquivo de áudio (reel da casa, narração), transcrever local com faster-whisper **com os parâmetros que desligam o corte do início** (`no_speech_threshold=1.0`, `log_prob_threshold=None`, `compression_ratio_threshold=None`, `temperature=[0.0, 0.2, 0.4]`, `beam_size=5`) — os padrões do Whisper **cortam silenciosamente os primeiros segundos**, e é ali que mora o gancho.
- **Checagem obrigatória: a primeira linha da transcrição tem que começar em `[ 0.0s]`.** Se começar em 3, 5 ou 11 segundos, a transcrição está truncada — rode de novo. Se realmente não há fala no início, confirme **olhando os frames**, nunca assumindo.
- **As três fontes são diferentes — precisa das três:** legenda (o que escreveram abaixo), texto na tela (o roteiro real das peças mudas), áudio transcrito (o roteiro real das peças faladas).

## 4. Descartar por função, não por métrica

Antes de entrar na biblioteca, duas perguntas:

```
1. O que o vídeo realmente DIZ?  (não a legenda)
2. Isso cumpre o TRABALHO da peça que eu preciso?
```

Se a resposta de 2 for não, **descarte por mais views que tenha**. Nove milhões de views não colocam uma lição dentro de um vídeo que não tem nenhuma.

E descarte o que a MiMi não consegue filmar: animação 3D, produção escala MrBeast, memes, review de produto alheio. **O filtro:** dá para filmar sozinha, no quarto, em menos de uma hora, com o frasco real? Se não, não entra. (Produção maior existe — `reels-transicoes`, `stop-motion` — mas é outro fluxo, com roteiro do catálogo, não molde alheio.)

## 5. Classificar — qual é a estrutura

Onze estruturas da Ava — rotule cada outlier com a que ele usa (prove o rótulo na transcrição; "nenhuma delas" é resposta válida e frequente; no máximo 2 por estrutura num lote de 15):

| Storytelling | Educacional |
|---|---|
| Hero's Journey (6 passos) · About Me (5) · The Lesson (4) · The Big Goal/Dream (4) · Challenge to Victory (6) · The Breakthrough (3) | 3 Levels · 2 People · X vs X · Action-Result · Did You Know |

Mais 8 modelos de peça: Tip/Hack · Myth · Viral Video Reaction · Step-By-Step · Common Mistake · Authority · Selling.

**Por que importa:** lições geram **comentários**, histórias geram **compartilhamentos**. Um outlier com muitos compartilhamentos e poucos comentários é o molde errado para uma peça que precisa gerar conversa/venda.

### Os 7 tipos de gancho — uma ideia vira sete vídeos

Shock · Comprehensive · Common Mistake · Comparison · Question · Negative · Tutorial. Quando um tema é bom, não escreva um roteiro — **escreva os sete ganchos e escolha**. Os outros seis são o conteúdo do mês que vem.

### Os 5 ganchos visuais, pelo nome

Clone · Prop · Vários jump cuts · Comparison · Random mic.

## 6. A saída — um cartão por outlier

Um arquivo `.md` por outlier, em `~/workspace/qc/pesquisa-reels-virais/`, **nomeado pelo CONCEITO do vídeo** — não pela conta:

```
YYYY-MM-DD - conceito.md        vale tentar
x YYYY-MM-DD - conceito.md      rejeitado
```

Cada cartão, nesta ordem:

```markdown
# @conta

*X views · Y seguidores · Zx · N s · nicho*
*likes · comentários · compartilhamentos*
*link*

*Gancho verbal: … Gancho escrito: … Gancho visual: …*

*Formato: qual estrutura e como é filmado*

---

## O ROTEIRO

```
[ 0.0s] …transcrição literal, com timestamps…
```

*A fórmula: o esqueleto com lacunas — `Dois caras têm um ___ diferente. O primeiro usa ___…`*

---

## MINHA VERSÃO (MiMi)

**Gancho verbal:** … **Gancho escrito:** … **Gancho visual:** …

```
…o roteiro da MiMi, na voz da Fabiana, 1ª pessoa…
```

Por que funciona · o que não pode mudar · notas de produção

---

## A LEGENDA

**A deles, literal:** …

*A fórmula: como essa legenda é construída*

**A nossa:** … (máx. 5 hashtags, termina com os 4 links da regra 12)
```

### Por que a legenda tem seção própria

A legenda faz um trabalho diferente do vídeo — em dezesseis outliers medidos, nenhum repetia o que o vídeo já dizia: só o CTA, só o título, a letra miúda da conta, o anúncio de fato (preço, horário, endereço, telefone), os contadores da série (`DIA 68/90`). **Copie a forma, não as palavras.**

## 7. Escrever "MINHA VERSÃO"

- **O molde é literal.** Só o que está entre parênteses muda. **O teste:** conte as frases do roteiro, conte os passos do molde. Mais frases que passos = enchimento. O que não couber não é informação cortada — **é outro vídeo**.
- Carrega o gancho e a estrutura: se a versão MiMi não abre com o gancho adaptado nem segue os mesmos passos, não é adaptação — é outro vídeo com o nome do outlier.
- **Nada técnico que a cliente não diz:** escreva com as palavras da cliente, do `BRAND-CONTEXT`. Cada termo de indústria que fica é uma espectadora perdida.
- **Nunca desacredite a Fabiana dentro do próprio ofício:** humildade cômica só funciona fora do que ela vende. Se a frase de ignorância lançar dúvida sobre o perfume que ela vai vender 3 segundos depois, está errada.
- **Nunca invente o que ela disse:** cada frase de diálogo tem que rastrear algo que o Elton/Fabiana de fato disseram. Se não rastreia, marque `(A CONFIRMAR)` e deixe o Elton aprovar.
- Se a peça promete um número, os passos têm que chegar nesse número.
- **Anti-repetição:** antes de fechar o cartão, conferir `POSTADOS.md`/`.json` + `ganchos-virais` — gancho, texto, cor ou CTA já usados não voltam. O molde novo vira entrada para `ganchos-virais` (banco da casa) — nunca copie o gancho alheio tal qual.

## 8. A escada de CTA (adaptada — sem ManyChat)

| Nível | CTA |
|---|---|
| ❌ Ruim | *"Me segue!"* · *"Vem comigo"* · qualquer coisa que não promete nada |
| ✅ Bom | *"Segue para mais dicas de perfume"* |
| 🏆 Ótimo | *"Quer aprender a (resultado concreto com número) em (prazo)? Segue que eu te mostro exatamente como"* **+ prova visual na tela** |

**Quatro tipos:** Seguir · Engajamento · WhatsApp · Nenhum. **Nunca "link na bio"** — o CTA da MiMi é salvar / marcar uma amiga / WhatsApp (11) 95854-6078.

## 9. Os erros que este método já cometeu (não repita)

| Erro | Como evitar |
|---|---|
| Escrever o roteiro pela legenda | Assista. Sempre |
| Aplicar o 5X sem o filtro de views absolutas | Filtro 1 antes do filtro 2 |
| Usar a professora como molde (os posts da Ava não são outliers) | Moldes vêm de contas de 1K–100K |
| Assistir um frame só | Mínimo 6 frames |
| Assistir frames sem ouvir | Transcreva. Sempre |
| Aceitar transcrição truncada | Primeira linha tem que ler `[ 0.0s]` |
| Encher o molde | Um passo, uma frase |
| Inventar fala da Fabiana | Rastreie cada frase à fonte |
| Confundir métrica alta com adequação | Descarte por função |
| Propor o que não dá para filmar | Sozinha, no quarto, em menos de uma hora |
| Assumir que um comando funcionou | Verifique cada saída |

## 10. O que não dá para automatizar

- **Decidir se uma peça vale o nome da MiMi.** Se só caça views e a Fabiana não teria orgulho, não proponha.
- **O valor dentro do roteiro.** Roube o molde — gancho, estrutura, formato, tema. **O valor é sempre dela.**

---

**Crédito:** toda a estratégia — regra 5X, sete ganchos, onze estruturas, escada de CTA, disciplina de legenda — é de **Ava Yuergens** (@personalbrandlaunch). Esta skill só automatiza o processo que ela ensina em aberto. Fonte do código: `w-avw/instagram-viral-reels-research-claude-skill` (MIT).

Ver também: `instagram-claude/viral` (pesquisa mensal por outlier + `swipe.py`), `instagram-claude/pesquisa-outliers` (outliers da própria conta + comentários + tendências), `ganchos-virais` (banco de 33), `viral-mundial` (10 regras virais), `reels` (roteiro de reel + 26 fórmulas).
