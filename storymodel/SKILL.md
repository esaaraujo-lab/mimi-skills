---
name: storymodel
description: Prancha storymodel/storyboard da Fabiana — folha de referência de identidade (20 cenas, ângulos, expressões, figurino, luz) para gerar imagem/vídeo mantendo o rosto e o corpo dela, e storyboard de cenas antes do reel/filme. Criada 13/12/2026 por ordem do dono, com método externo auditado.
---

# Storymodel — MAISON de MiMi (tipo 46)

**REGRA ANTI-REPETIÇÃO (o dono, 05/12/2026):** formato já postado não é novo —
reutilizar exige textos, ganchos, cores e CTAs novos; conferir POSTADOS
antes de criar. Prancha é referência de identidade, nunca peça postável
como está (painéis numerados não vão pro feed).

## 1. O que é

Dois usos, um nome:

1. **Folha de referência da modelo (model sheet):** prancha com a mesma
 pessoa em muitos ângulos, expressões e enquadramentos, mesmo figurino e
 mesma luz. Serve de referência de identidade pra geração de imagem/vídeo:
 o modelo gerador lê a prancha e mantém rosto, cabelo, corpo e figurino
 consistentes entre cenas — em vez de inventar uma mulher parecida a cada
 geração (o erro "parecido" já rejeitado pelo dono no J'adore 3D).
2. **Storyboard de cenas:** prancha numerada da sequência de um reel/filme
 (plano, ação, perfume em cena) aprovada em still antes de renderizar
 vídeo — o portão still-first da casa aplicado à narrativa inteira.

Não substitui foto real do produto: frasco continua vindo da foto real
(Regra nº 0), integrado à cena (Regra nº 2), com metadados MiMi
(Regra nº 3). Prancha da Fabiana é referência da pessoa, não do perfume.

## 2. Nossas pranchas (exemplos da casa)

Inventário completo em `~/workspace/qc/storymodel/INVENTARIO.md` — referência
aprovada do dono, nunca apagar:

- **Storyboard Model Study, 20 cenas** (13/12/2026): Fabiana de vestido
 verde-azulado com rosa — frente, 3/4, perfil, sorrindo, rindo, olhos
 fechados, cheirando a rosa, corpo inteiro. É o padrão de folha de
 identidade: 20 painéis, figurino único, luz única, fundo neutro.
- **Prancha vestido dourado / Tharwah Gold** (13/12/2026): narrativa de
 festa no jardim ao entardecer, painéis 1–7 e 12–20 (faltam 8–11) —
 chegada, caminhada, retrato, borrifada, brinde, frasco na pedra, saída.
 É o padrão de storyboard narrativo. Tharwah Gold não consta no catálogo
 (conferido 13/12): referência visual, sem preço/estoque afirmado.
- **Storymodel La Nuit Trésor** (30/11/2026): peça única que virou o
 Formato A da skill `boa-noite`; a prancha original nunca chegou.

Storymodel do dono: não existe no acervo nem no Drive (busca 13/12). Se
ele enviar, entra no inventário e nesta skill.

## 3. Como montar uma prancha nova

1. **Fonte real primeiro:** partir de fotos reais de ensaio da Fabiana.
 Prancha gerada sem foto-fonte real não entra — identidade inventada
 não é a Fabiana.
2. **Grade numerada:** 12 a 20 painéis, leitura esquerda→direita,
 cima→baixo, número em cada painel. Cobertura mínima de identidade:
 frente neutra, frente sorrindo, 3/4 dos dois lados, perfil dos dois
 lados, olhar pra cima, olhos fechados, rindo, meio-corpo e corpo
 inteiro. Pra narrativa: abertura do cenário, entrada, retrato, ação
 com o frasco (borrifar, cheirar o pulso), detalhe do figurino, frasco
 sozinho na cena, fechamento/saída.
3. **Consistência travada:** mesmo figurino, mesmo cabelo, mesma luz e
 mesma temperatura de cor em todos os painéis; o que muda é ângulo,
 expressão e ação. Descrever a identidade uma vez, curto e fixo
 (cabelo, tom de pele, traços, figurino, acessório-assinatura), e
 repetir essa descrição idêntica em cada prompt de painel — descrição
 que muda de painel pra painel é identidade que deriva.
4. **Inventário visual antes de gerar:** extrair das fotos-fonte os
 traços que identificam (corte e mechas do cabelo, sobrancelha, sorriso,
 acessórios, tatuagem visível) e conferir painel a painel contra eles.
5. **Aprovação em still:** prancha pronta vai ao dono antes de virar
 cena/vídeo. Painel com rosto errado descarta só aquele painel e
 regenera só ele (Regra nº 0).

## 4. Como usar na geração

- **Imagem:** anexar a prancha como referência de identidade junto da
 foto real do frasco; prompt pede a cena nova mantendo a pessoa da
 prancha e o frasco da foto. Dialeto por modelo em `prompts-mimi`
 §3.10 (FLUX sem negativo, Qwen-Edit com keep-list, etc.).
- **Vídeo:** storyboard aprovado vira roteiro de planos; cada painel
 vira um beat com câmera e movimento contínuo (Regra nº 4; Girl Zoom
 In é a exceção nomeada). Prompt de vídeo por painel com identidade,
 figurino, luz e direção de tela explícitos — continuidade não se
 presume, se escreve.
- **Duas fases, sempre:** primeiro a prancha/still aprovado, depois o
 vídeo. Nunca gerar vídeo direto de prompt solto quando existe prancha.
- Texto nunca sobre a foto/prancha gerada; frase vai na peça final pela
 skill do formato (boa-noite, tweet-fundo-fixo, v5).

## 5. QC da prancha

- Rosto é a Fabiana em todos os painéis (olho do dono decide).
- Figurino, cabelo, luz e cor constantes; sem painel com outra pessoa.
- Frasco, quando aparece, é o da foto real: rótulo, forma e cor intactos.
- Numeração completa e legível; painel faltante registrado (ex.: 8–11
 da prancha dourada), nunca inventado em silêncio.
- Metadados MiMi na cópia de trabalho (Regra nº 3), original do dono
 intacto. Foto pessoal não vai pro repo público de skills.

## 6. Fontes externas incorporadas (método, auditado 13/12/2026)

Busca GitHub ampla; incorporado só método, nenhum código instalado nem
texto copiado:

- `puntorigen/avatar-skills` (MIT) — storyboard em duas fases (prancha
 numerada aprovada antes do prompt de vídeo), inventário visual da
 referência e descrição compacta e fixa do personagem repetida por painel.
- `AIcentury/claude-higgsfield-skill` (MIT) — character sheet como
 turnaround + estudo de expressões + retrato-herói + figurino, identidade
 travada; storyboard com gramática de câmera e continuidade explícita.
- `Nuos/cinematic-storyboard-generator` (sem licença — só método, sem
 cópia) — grade 3x3 por folha, consistência de figurino/luz/geografia
 entre folhas, prompt de vídeo casado com cada painel.
- Descartado: biblioteca de prompts verbatim de criadores e skill que
 manda texto pra serviço externo (mesmo critério da frente de prompts).

## Relacionadas

`prompts-mimi` (dialetos por modelo e folha de referência), `boa-noite`
(Formato A nasceu de storymodel), `imagem-ia` e `master-criacao-imagem`
(rotas de geração), `edicao-video` (planos e movimento), `qc` (Regras
0–4), `catalogo-perfumes` (dado do perfume, sempre),
`mimi-criativos` § Storymodel e storyboard profissional (23/12/2026:
fontes GH auditadas, método pessoa/produto/objeto e checklist QC).

### Padrão visual adotado (24/12/2026)
Storymodel/bible já nasce no padrão oficial de `mimi-criativos` § Padrão ADOTADO: mapear cada elemento de cena a uma nota do catálogo, declarar fundo/cor da peça na rotação (sem repetir o anterior) e área de texto legível fora do frasco. Exemplo aprovado: bible do pack Sapatinho bc-124.

### Estilo desenho 3D de diálogo (25/12/2026)
personagens 3D cartoon em loja quente, balões de fala grandes no topo,
diálogo objeção→resposta em sequência, expressões exageradas legíveis.
Método MiMi sem copiar arte/personagem/texto: Fabiana cartoon a partir
do storymodel aprovado (cabelo ombro mechas grisalhas, vestido verde-
azulado, pingente dourado), cliente genérico original, frasco da foto
real exatamente igual, balões compostos depois (nunca texto na geração),
arco objeção→prova na pele→valor→CTA WhatsApp, sons alternados e
0,85x. Exemplo: `qc/gerados/storyboard-desenho-moca-25-12/` (Chants
Tenderina, 6 painéis com ficha tempo/câmera/áudio/transição).

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
