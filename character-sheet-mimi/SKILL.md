---
name: character-sheet-mimi
description: Folha de personagem e produto com identidade travada para a MAISON de MiMi — grade de ângulos/expressões da Fabiana e do frasco a partir de foto real, sem ComfyUI nem modelo pesado. Reescrita clean-room nossa, licença MIT, 23/12/2026.
---

# Character Sheet — MAISON de MiMi

Licença: MIT (texto nosso, MAISON de MiMi). Inspiração: função de
folhas de personagem públicas auditadas em 23/12/2026; nenhum
texto, prompt, template ou código de terceiros foi copiado.

Cruza com `storymodel` (tipo 46, pranchas da Fabiana em
~/workspace/qc/storymodel/), `mimi-criativos` e
`storyboard-video-ia-mimi`. Sem dependência de ComfyUI, GPU ou
modelo baixado: prancha montada em Python (Pillow) de fotos reais.

## Pessoa (Fabiana)
- Fonte: fotos reais de ensaio, nunca identidade inventada.
- Grade 12–20 painéis numerados, figurino e luz únicos: frente
 neutra/sorrindo, 3/4 dos dois lados, perfil dos dois lados,
 olhar para cima, olhos fechados, rindo, meio-corpo, corpo
 inteiro, mãos segurando frasco.
- **Perfil travado:** rosto, cabelo, tom de pele, figurino e luz
 descritos em texto curto que acompanha toda geração.
- **Lista Avoid:** o que a geração não pode mudar (formato do
 rosto, cor do cabelo, idade aparente, figurino) — deriva de
 identidade reprova a cena.

## Produto (perfume)
- Fonte: foto real do catálogo, frasco exatamente igual
 (Regra nº 0); IA nunca redesenha rótulo, cor ou formato.
- Grade: frente, 3/4, detalhe do rótulo, tampa, caixa ao lado,
 frasco na mão, escala com objeto conhecido.
- **Perfil travado:** nome, ml, cor do líquido, formato, rótulo;
 preço/notas só do catálogo.
- **Lista Avoid:** frasco cortado, rótulo ilegível ou trocado,
 caixa de outro perfume, texto sobre o vidro.

## Script
`scripts/montar_folha.py saida.jpg foto1.jpg foto2.jpg ...`
monta a grade numerada com Pillow, painéis quadrados, fundo
neutro, número no canto. Rótulos por arquivo opcional via
`--rotulos "frente,3/4,perfil"`.

## Ver também — quando usar cada uma
- **Esta (`character-sheet-mimi`, nossa, MIT):** rota oficial MiMi — prancha Pillow de fotos reais, sem ComfyUI/GPU.
- **`muse-character-sheet` (externa original, sem licença no repo de origem):** só referência técnica local do node ComfyUI 5 poses; modelos/LoRAs só com ordem do dono, nunca publicar. Ver `../muse-character-sheet/LEIA-ME.md`.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
