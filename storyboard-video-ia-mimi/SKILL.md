---
name: storyboard-video-ia-mimi
description: Storyboard para vídeo gerado por IA na MAISON de MiMi — do roteiro à prancha de painéis com tempo, câmera, ação, texto em tela e transição, aprovada em still antes de gerar. Reescrita clean-room nossa, licença MIT, 23/12/2026.
---

# Storyboard para Vídeo IA — MAISON de MiMi

Licença: MIT (texto nosso, MAISON de MiMi). Inspiração: função de
geradores de storyboard públicos auditados em 23/12/2026; nenhum
texto, prompt ou código de terceiros foi copiado.

Cruza com `mimi-criativos` (storymodel/storyboard profissional),
`storymodel` (tipo 46), `motion-design` (preset entrada 0,5s) e
`edicao-video`. QC da casa vale inteiro: foto real do perfume
exatamente igual (Regra nº 0), cena integrada sem colagem
(Regra nº 2), metadados MiMi (Regra nº 3), movimento suave sem
balanço (Regra nº 4), sem texto sobre o frasco, sem nome de marca
designer.

## Fluxo
1. **Roteiro primeiro:** abertura/gancho, desenvolvimento, fecho/CTA,
 uma ideia por cena, frase de tela curta.
2. **Quebra em planos:** cada plano 2–7s; total do reel definido
 antes (15s, 30s ou 38s padrão da casa).
3. **Ficha por painel:** número, tempo de entrada/saída, enquadramento
 (aberto/médio/detalhe), movimento de câmera com direção
 (dolly in/out, pan, estático), ação, texto exato em tela, áudio
 (narração/música/silêncio), transição para o próximo.
4. **Prancha visual:** painéis 9:16 com composição real da cena
 (frasco da foto real recortado e integrado), selo numerado,
 seta de câmera. Grade de caixas com texto não é storyboard.
5. **Checagem lógica:** continuidade de luz, figurino, posição do
 frasco e direção do olhar entre planos vizinhos; salto sem
 motivo volta para o roteiro.
6. **Portão still-first:** prancha aprovada pelo dono antes de
 gerar/renderizar vídeo. Plano reprovado refaz só ele.
7. **Geração:** prompt de vídeo por plano descrevendo só o que
 muda; identidade travada pela folha de personagem/produto
 (`character-sheet-mimi`); produto nunca redesenhado pela IA.

## Script
`scripts/ficha_storyboard.py roteiro.json` gera a ficha .md dos
painéis a partir de lista de cenas (tempo, câmera, ação, texto,
áudio, transição), validando soma dos tempos.

## Ver também — quando usar cada uma
- **Esta (`storyboard-video-ia-mimi`, nossa, MIT):** rota oficial MiMi — storyboard 9:16 still-first com QC 0–4.
- **`seedance-storyboard-generator` (externa original, sem licença no repo de origem):** só referência técnica local p/ Seedance 2.0 (roteiro/assets/episódios); nunca copiar prompt nem publicar. Ver `../seedance-storyboard-generator/LEIA-ME.md`.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
