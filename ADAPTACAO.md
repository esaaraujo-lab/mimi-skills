# Adaptando estas skills a outro nicho

Estas skills nasceram numa perfumaria (MAISON de MiMi), mas a estrutura serve
para qualquer negócio que posta todo dia: loja, clínica, restaurante,
imobiliária, infoproduto, serviço local. O que muda é o conteúdo das skills
de fundação — os formatos e procedimentos continuam valendo.

## 1. Troque a marca

- `skill-master` — reescreva o índice com os ramos do seu negócio e o nome
  da sua marca; é a porta de entrada que o agente lê primeiro.
- `regras-de-ouro` — substitua as regras da casa pelas suas (o que nunca
  fazer, padrão de qualidade, proibições). Mantenha a ideia: regra escrita
  vale mais que gosto do dia.
- `qc` — troque os critérios de aprovação visual pelos do seu nicho, mas
  mantenha o fluxo: nada posta sem passar pelo QC.

## 2. Troque o catálogo

- Crie a sua skill de catálogo (produtos/serviços, preços, estoque) — ela
  não vem neste repo de propósito. Toda copy deve citar só dado que existe
  no catálogo; o que não está lá é "não informado", nunca inventado.
- Nas skills de formato (`carrossel-*`, `tweet*`, `boa-noite*`), troque os
  exemplos de perfume pelos seus produtos, mantendo estrutura, número de
  slides e posição de preço/CTA.

## 3. Troque a voz

- `copywriting`, `copy-anuncios`, `legendas-instagram`, `ganchos-virais` —
  redefina persona, tom e frases proibidas. Se há uma pessoa que é a cara
  do negócio, dicas e conselhos saem na voz dela, em primeira pessoa.
- `reels-narrados` — troque voz, ritmo e moldes de roteiro pelos seus.

## 4. Troque as regras de imagem e vídeo

- `master-criacao-imagem`, `imagem-python`, `imagem-ia`, `foto-produto` —
  mantenha o princípio "imagem nasce da foto real do produto, integrada à
  cena, sem texto escrito por IA na imagem" e adapte paleta, proporções e
  metadados à sua marca.
- `edicao-video`, `reels-transicoes`, `stop-motion` — procedimentos são
  genéricos; troque exemplos e velocidade padrão se precisar.

## 5. Troque horários e operação

- `plano-postagem` — ajuste grade de horários, frequência e formatos à sua
  rotina. Mantenha: plano não é aprovação; cada post é aprovado na hora;
  nunca agendar e deixar marcador de aprovação ao mesmo tempo (duplica).
- `postados` — comece o seu registro do zero; é ele que impede repetição
  de texto, gancho, cor e CTA.
- `analytics-perfil`, `testes-ab-criativos`, `crescimento-instagram` —
  troque métricas-alvo e rotina de leitura pelos seus números.

## 6. O que pode apagar sem dó

Skills muito específicas da MiMi (ex.: `carrossel-relojoaria`,
`comandos-muse-mimi`, `gta-cinematico`, `teste-webapp`) podem sair ou virar
molde. Ao apagar, remova também a referência no seu `skill-master` para não
deixar link quebrado.

## Checklist de adaptação

- [ ] Marca, @, site e WhatsApp comercial trocados em todas as skills
      (`grep -ri "mimi" .` não retorna nada seu por engano)
- [ ] Catálogo próprio criado e citado como fonte única de preço/estoque
- [ ] Voz/persona redefinida; frases proibidas listadas
- [ ] Regras de QC reescritas para o seu produto
- [ ] Grade de horários própria em `plano-postagem`
- [ ] `postados` zerado e em uso desde o primeiro post
- [ ] Nenhum segredo (chave, token, senha, Pix, CPF) dentro das skills —
      segredo mora no cofre do agente, nunca em Markdown versionado
