---
name: restyle-3d-cg
description: Restyle 3D CG da MAISON de MiMi — reestilizar foto de pessoa enviada pelo dono como animação 3D CG infantil preservando os traços; nunca foto de produto.
---

# Restyle 3D CG — MAISON de MiMi

Reestilizar a foto de uma pessoa como animação 3D CG infantil estilizada, preservando os traços dela. Formato pedido pelo dono 2 vezes (03/12 e 04/12/2026), sempre com o prompt dele, palavra por palavra.

## Exemplos validados
1. **03/12/2026** — foto de documento (`~/workspace/user/files/file_0_yrdp.jpg`) → `~/workspace/imagine_media/media-generation-anima-o-infantil-em-3d-cg-esti-0-fa6b926d-012b-4163-a8d7-7d4632673b7f.webp`
2. **04/12/2026** — foto de homem de gorro preto (`~/workspace/user/files/file_0_7593.jpg`) → `~/workspace/imagine_media/media-generation-anima-o-infantil-em-3d-cg-esti-0-79e330fd-4984-437e-82ba-cf03673a9cac.webp` (gorro, tom de pele, olhos castanhos, bigode/cavanhaque, brinco e expressão preservados, conferido visualmente)

## Padrão
- **Entrada:** foto real da pessoa, enviada pelo dono, com o prompt dele.
- **Estilo:** animação 3D CG infantil estilizada (estilo filme de animação), traços, cor de pele, cabelo, olhos e expressão preservados — é um restyle, não outra pessoa.
- **Ferramenta:** media image tool (geração de imagem), com a foto de entrada como referência.
- **Saída:** `.webp` em `~/workspace/imagine_media/`; conferir visualmente antes de entregar (traços preservados, nada trocado).

## Regras
- Só restylizar foto que o dono mandar, com o pedido dele — nunca por conta própria.
- Nunca aplicar a foto de produto (Regra nº 0: perfume só deriva da foto real do produto, sem restyle).
- Nunca apresentar o restyle como foto real da pessoa.
- ⚠️ O texto exato dos prompts usados não ficou salvo em arquivo (só o resumo nas memórias de 03–04/12) — a skill registra o padrão e os exemplos, não o prompt verbatim. Se o dono mandar o prompt de novo, guardar o texto aqui.

## Procedimento

1. Receber a foto real da pessoa e o prompt do dono — sem os dois, parar e pedir; nunca restylizar por conta própria nem aplicar a foto de produto.
2. Gerar com a foto de entrada como referência, usando o prompt dele palavra por palavra.
3. Conferir visualmente a saída contra a entrada: traços, cor de pele, cabelo, olhos, expressão e acessórios preservados; se virou outra pessoa, descartar e regenerar só essa.
4. Entregar o `.webp` de `~/workspace/imagine_media/` como restyle, nunca como foto real.
5. Se o dono mandar o texto exato do prompt, guardar verbatim nesta skill (hoje só há o padrão e os exemplos).

## Relacionadas

`imagem-ia` (geração a partir de foto) · `qc` (Regra nº 0 — nunca em foto de produto) · `master-criacao-imagem` (ramo imagem)

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
