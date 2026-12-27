---
name: imagem-python
description: Criar imagens da MAISON de MiMi com Python/Pillow a partir da foto real do produto — a rota padrão de geração. Use quando for montar qualquer peça visual (carrossel, story, tweet, capa, tile de texto) a partir de uma foto aprovada.
---

# Criação de imagem com Python — MAISON de MiMi

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4) + `legendas-instagram` (texto legível) + `sistema-cores-60-30-10` (paleta). **Regra do Python (o dono, 03/12/2026): "A regra é sempre dar preferência para a geração com o python."** Esta é a rota padrão — IA só quando o dono pedir frame a frame (ver `imagem-ia`).

## 1. O que é

Geração de imagens com Python (Pillow + ffmpeg) **a partir da foto real do produto** — nunca do zero, nunca aleatória. É assim que foram feitos todos os carrosséis recentes que passaram no QC: slides, stories, tweets, tiles de texto, capas, fundos estendidos, recortes de camadas.

## 2. Quando usar

- Montar qualquer peça visual cuja foto-modelo existe no QC (`~/workspace/qc/`).
- Estender o fundo da própria foto até preencher o quadro 9:16 (a forma aprovada no QC de mostrar a foto menor/centrada — **nunca colar a foto sobre fundo, nem sobre fundo desfocado dela mesma: isso é colagem, Regra nº 2**).
- Recortar camadas (frasco/fundo) para animação — `rembg` local (u2net), inferência na foto reduzida para 1024 px (a full-res estoura a memória).
- Desenhar texto sobre quadros (título, notas, preço, CTA) com as regras de `legendas-instagram`.
- Corrigir metadados MiMi sem reencodar (`qc_check.py --fix`, piexif).

## 3. Como usar — o fluxo

1. **Foto-modelo:** a foto real do produto, enviada pelo dono e aprovada no QC. Sem foto-modelo, parar e avisar — nunca gerar sem ela (Regra nº 0).
2. **Consultar:** `catalogo-perfumes` (dados reais — notas, preço, ml, estoque) + `postados` (não repetir) + `sistema-cores-60-30-10` (paleta da peça).
3. **Montar com Pillow:** abrir a foto, compor (fundo estendido, quadro, faixa, bloco de texto), desenhar o texto com as fontes certas (Serifada Bold corpo, Poppins Bold gancho/preço/CTA), exportar no formato do tipo (carrossel, story 720x1280 ou 1080x1920, tweet 1080x1350).
4. **QC:** rodar `qc_check.py` até 0 falhas (com `--fix` só para metadados). **O olho do dono é o QC final** — verificação por quadro nunca prova sucesso sozinha.
5. **Registrar** em `POSTADOS.json` + `.md` depois de postar/agendar.

## 4. Scripts reais (não reinventar)

| Script | O que faz |
|---|---|
| `~/workspace/qc/qc_check.py` (+ `--fix`) | QC automático + correção de metadados MiMi sem reencodar |
| `~/workspace/tools/stop-motion/gerar_stopmotion.py` | Filme/animação a partir de UMA foto base (Pillow + ffmpeg) |
| `~/workspace/tools/stop-motion/recortar_camadas.py` | Recorte de camadas com rembg local |
| `~/workspace/tools/reels-mimi/gerar_reel.py` | Reels cinematográficos (Ken Burns, xfade, legendas .ass) |
| `~/workspace/qc/carrossel/*/build_*.py` e `~/workspace/qc/gerados/novos-criativos/build_pilotos.py` | Builders de séries/carrosséis (modelo: 1 script reproduzível por peça) |
| `~/workspace/tools/instagram-oficial/postar_story.py`, `agendar_feed.py` | Publicação/agendamento via API oficial |

Intermediários de render vão para o disco ao lado da saída — **nunca em /tmp** (tmpfs de 512 MB).

## 5. Regras inegociáveis

- **Nunca escrever texto na imagem gerada** (Regra nº 0) — o texto é composto no builder, sobre a imagem pronta, nunca dentro da geração.
- **Nunca inventar/alterar frasco, rótulo, cor ou forma** — a imagem deriva sempre da foto real.
- **Nunca colar a foto num fundo** (Regra nº 2) — integração, não colagem; fundo desfocado da própria foto também é colagem.
- **Sem movimento de balanço nem tremendo** em vídeo (Regra nº 4); velocidade padrão 0,75x.
- **Metadados MiMi em tudo** (Regra nº 3) — nunca metadado de IA; imagem boa sem metadado é corrigida, nunca descartada.
- **Uma variável por vez** ao corrigir: se a peça sair errada, descartar só ela e corrigir só o que errou.

Ver também: `imagem-ia` (rotas de IA, quando o Python não basta), `prompts-mimi` (escrever o prompt, quando houver geração por IA), `qc`, `legendas-instagram`, `master-criacao-imagem` (sub-master do ramo).

## Enriquecimento operacional (13/12/2026)

### Receita de builder (1 script reproduzível por peça)
1. Entradas nomeadas no topo do script: foto-modelo, slug do catálogo, textos já conferidos (notas/preço/ml do JSON, não digitados de memória), paleta 60-30-10, formato de saída (1080x1350 feed, 720x1280 ou 1080x1920 story/reel).
2. Compor sem colar: foto full-bleed com crop de cobertura ou fundo estendido da própria cena integrada; nunca foto menor sobre fundo liso nem sobre blur dela mesma (Regra nº 2). Bolinha/recorte circular só onde o formato manda (Tweet Tipo 1, slide de notas do bom dia) com borda dourada.
3. Texto por último, no builder: Serifada Bold corpo, Poppins Bold gancho/preço/CTA; corpo ≥40px a 720x1280 (escalar ×1,5 a 1080x1920); linha longa quebra, fonte não encolhe; contraste por bloco #FFF3C6, contorno 3–4px ou faixa opaca (`legendas-instagram`); meio do quadro livre para o produto; preço só no slide do perfume e só em estoque; CTA só no último slide.
4. Exportar JPEG no tamanho do formato, aplicar metadados MiMi sem reencodar (`qc_check.py --fix`), rodar `qc_check.py` até 0 falhas e olhar cada slide no tamanho do celular antes de declarar pronto — frame check não substitui o olho do dono.
5. Intermediários ao lado da saída no disco, nunca em /tmp (tmpfs 512MB já estourou render). Script fica junto da peça para refazer 1 slide sem remontar o lote.

### Exemplo
Bom dia J'adore (`qc/gerados/bom-dia-01-12-jadore/`): capa foto real + "Bom dia!", notas em 3 blocos (saída/coração/fundo só do catálogo), fechamento azul-marinho #102030 com CTA WhatsApp. Reusar a estrutura, nunca a frase ("O cheiro suave que abraça e fica" é do J'adore) nem a paleta sem conferir a anterior.

### Erros a evitar
- Encolher fonte para caber nota longa (defeito v6 Chance, ~28px ilegível) — quebrar linha ou encurtar frase sem cortar dado do catálogo.
- Texto sobre frasco/rosto, faixa escura cortando a foto no meio (gradiente com y0 errado, já corrigido em `gerar-variantes.py` da boa noite), CTA cobrindo a 2ª linha da frase (posição do CTA é dinâmica, teste v7).
- rembg em full-res (estoura memória): inferência na foto reduzida a 1024px.
- Corrigir 3 coisas de uma vez: uma variável por vez, descartar só a peça errada.

### Aceite
Script reproduz a peça do zero, QC 0 falhas, texto legível no celular, metadados MiMi, registro no POSTADOS após postar. IA só quando Python não basta e o dono pede (`imagem-ia`).

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
