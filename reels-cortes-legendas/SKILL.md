---
name: reels-cortes-legendas
description: Cortes curtos verticais a partir de vídeos longos da MAISON de MiMi — transcrição local (faster-whisper), seleção de trechos com pontuação, reframe 9:16, legendas animadas e exportação por plataforma. Use quando o dono pedir para transformar um vídeo longo (live, rotina, depoimento) em reels/cortes para Instagram.
---

# Reels — Cortes e Legendas — MAISON de MiMi

> **Adaptação MiMi das regras da casa (valem por cima de tudo):** `mimi-criativos/BRAND-CONTEXT.md` + `qc` (Regras 0–4) + `legendas-instagram` (texto legível) + `reels-transicoes` (montagem) + `reels-narrados` (narração).
> - **Regra nº 0:** o corte nasce de vídeo real da MiMi (Fabiana, produto, rotina); nunca gerar cena do zero. Sem vídeo-fonte, parar e avisar.
> - **Nunca escrever texto na imagem gerada** — as legendas aqui são texto queimado sobre o vídeo, no padrão `legendas-instagram` (Poppins Bold 46 px a 720x1280, bloco amarelo #FFF3C6 ou contorno, máx. 2 linhas, meio do quadro só do produto).
> - Sem marca de designer; sem preço quando esgotado (ver `catalogo-perfumes`).
> - CTA "comenta X que eu te mando" **PROIBIDO** pela regra 6, sem exceção.
> - Metadados MiMi (Regra nº 3) no arquivo entregue; regra anti-repetição: conferir `postados` — trecho, gancho ou frase já postada não volta.
> - Cores: fundo azul forte escuro #1A2E5A + 60-30-10; voz da Fabiana em 1ª pessoa.
> - Vídeo MiMi é dinâmico e suave: **nada de balanço, tremor ou vai-e-vem lateral** (Regra nº 4); cortes em pontos naturais de fala, nunca no meio da palavra.
> - Nada é postado sem aprovação do dono — o corte é rascunho até ele aprovar.
>
> **Fonte e licença:** adaptado de `claude-shorts` / `shorts` (Daniel Agrici, `claude-shorts/SKILL.md` — fonte externa, não é skill local em `custom-skills/`) — MIT License, Copyright (c) 2026 Daniel Agrici. Só o método (pipeline) foi adaptado; **nenhum script foi copiado nem instalado**. O `setup.sh`/`install.sh` da fonte baixa pacotes e cria ambientes — **opt-in, documentado aqui, NÃO rodado**: só executar por ordem expressa do dono, depois de revisar o que será instalado. A fonte usa Remotion (Node) para renderizar legendas; na MiMi, a rota preferida de legenda queimada é ffmpeg + `.ass` (`reels-transicoes`, `legendas-instagram`) — Remotion só se o dono pedir.

## O que você recebe

- Trechos curtos (15–55 s) extraídos de um vídeo longo, pontuados por gancho, coerência, emoção, densidade de valor e desfecho.
- Reframe vertical 9:16 (1080x1920) com o rosto/produto centralizado.
- Legendas animadas no padrão MiMi (`legendas-instagram`).
- Exportação por plataforma (Instagram Reels primeiro; YouTube Shorts e TikTok só se o dono pedir).

## Pipeline em 10 passos

### 1. Preflight
Conferir o vídeo-fonte: duração, resolução, áudio presente e não silencioso, espaço em disco. Falha aqui → parar e reportar; aviso → perguntar ao dono se segue. Detectar GPU (transcrição e exportação são mais rápidas com ela; sem GPU, funciona na CPU, mais devagar).

### 2. Transcrever — local, faster-whisper
Transcrição local com faster-whisper (sem nuvem, sem enviar o vídeo para fora), com timestamps por palavra. Saída em dois formatos: `segments[]` (estilo WhisperX, com timestamps de palavra, para leitura) e `captions[]` (`{text, startMs, endMs}`, para renderizar). Reportar: tempo de transcrição, nº de palavras, idioma detectado.

### 3. Detectar o tipo de conteúdo
- **talking-head** (Fabiana falando para a câmera): crop central com seguimento de rosto para 9:16.
- **tela** (gravação de tela): layout emoldurado, conteúdo centralizado, sem cortar informação.
- **podcast/conversa**: lado a lado ou crop central por falante.
Perguntar ao dono se ele quiser forçar outro tipo.

### 4. Analisar — ler a transcrição e pontuar candidatos
Pontuar 8–12 trechos candidatos (15–55 s) em 5 dimensões:

| Dimensão | Peso | O que procurar |
|---|---|---|
| Força do gancho | 0,30 | Afirmação forte, lacuna de curiosidade, promessa de valor |
| Coerência sozinho | 0,25 | Faz sentido completo sem o resto do vídeo |
| Intensidade emocional | 0,20 | Opinião forte, surpresa, humor, paixão |
| Densidade de valor | 0,15 | Dica acionável, dado, método por segundo |
| Qualidade do desfecho | 0,10 | Fechamento satisfatório — revelação, conclusão |

**Nota ponderada** = soma (nota × peso), escala 0–100. Para cada candidato: timestamps de início/fim, frase-gancho sugerida (primeiros 3 s) e 1 frase de motivo.

**Limpeza da transcrição:** produzir legendas limpas — remover preenchimentos ("né", "tipo", "sabe", "então"), corrigir erros óbvios de transcrição pelo contexto, consolidar fragmentos — **sem mudar nenhum timestamp**, só o texto.

### 5. Apresentar — candidatos para o dono escolher
Tabela com nº, tempo, duração, nota, gancho e motivo. Perguntar: **quais trechos?** ("todos", números, ou "nenhum, reanalisar") · **estilo de legenda?** (bold / bounce / clean — ver abaixo) · **plataforma?** (Instagram primeiro; as demais só se pedidas). **Nunca renderizar sem a escolha do dono.**

### 6. Aprovar — ajuste interativo
Mostrar os trechos escolhidos com timestamps exatos; aceitar ajustes ("volta o início do trecho 2 em 3 segundos"); confirmar a seleção final; estimar o tempo de renderização. Registrar os trechos aprovados.

### 7. Ajustar os cortes aos pontos naturais de fala
Encaixar início/fim nos limites de palavra e frase (preferir início de frase, estender o fim até a próxima fronteira de frase se estiver a até 3 s), +300 ms após a última palavra, usar detecção de silêncio para achar pausas naturais. Duração final: mín. 5 s / máx. 60 s. Reportar os ajustes por trecho.

### 8. Preparar — extrair e calcular o reframe
Extrair cada trecho com ffmpeg em cópia de stream (`-c copy`, sem reencodar, quase instantâneo). Calcular o reframe 9:16 por trecho conforme o tipo de conteúdo.

### 9. Renderizar — legendas no padrão MiMi
Rota MiMi: ffmpeg + `.ass` (`legendas-instagram`: Poppins Bold 46 px a 720x1280, bloco amarelo #FFF3C6, máx. 2 linhas). Estilos da fonte, adaptados:

| Estilo | Visual | Melhor para |
|---|---|---|
| **bold** | MAIÚSCULAS, pop-in, palavra ativa em amarelo | Educação, motivação, dica direta |
| **bounce** | Escala animada, cores vivas rotativas | Entretenimento, reação, energia |
| **clean** | Fade mínimo, branco + sombra | Profissional, calmo, entrevista |

A fonte renderiza via Remotion (Node + Chrome); usar só se o dono pedir — o padrão MiMi é ffmpeg/`.ass`.

### 10. Exportar — otimizado por plataforma
- **Instagram Reels:** H.264 High 4.2, 4,5 Mbps (maxrate 5000k), AAC 128k, 1080x1920.
- **YouTube Shorts:** H.264 High 4.2, 12 Mbps, AAC 192k (só se pedido).
- **TikTok:** H.264, CRF 18, preset slow, AAC 128k (só se pedido).
Com NVENC: `h264_nvenc -preset p5 -tune hq` (5–10x mais rápido). **Validação pós-exportação:** arquivo reproduzível, 1080x1920, trilha de áudio presente e não silenciosa, tamanho dentro do limite da plataforma, codec H.264, duração 3–90 s. Falha → re-renderizar ou re-exportar antes de entregar.

## Regras importantes

1. **Sempre o preflight** antes de qualquer processamento.
2. **Sempre apresentar os trechos para aprovação** — nunca renderizar sem a confirmação do dono.
3. **Corte por cópia de stream** — nunca reencodar ao cortar trechos (`-c copy`).
4. **Um trecho por vez** no relatório de progresso da renderização.
5. **Limpar o temporário ao final** — oferecer apagar a pasta temporária após a exportação.
6. **Respeitar a escolha do dono** — "reanalisar" volta ao passo 4.

## Instalação (opt-in — NÃO rodado)

A fonte traz `setup.sh`/`install.sh` (baixa pacotes, cria venv `~/.shorts-skill`/`~/.video-skill`, `npm install` no Remotion) e `requirements.txt`. **Nada disso foi executado.** Para usar o pipeline, o dono precisa ordenar a instalação — e antes dela, revisar o que será instalado. Dependências do método: Python 3 + faster-whisper (+ venv próprio), ffmpeg, Node + Remotion (só se o estilo Remotion for pedido). Erros comuns: transcrição falha → checar o venv e tentar modelo menor (`--model small`, pouca VRAM); exportação falha → checar `ffmpeg -version` e tentar codificação por CPU se o NVENC falhar; sem espaço → limpar o temporário.

## Parâmetros

| Parâmetro | Padrão | Quando mudar |
|---|---|---|
| Modelo Whisper | `large-v3` | `--model small` com pouca VRAM (< 6 GB) |
| Limite de nota | 60 | Abaixar em vídeos longos com poucos destaques |
| Duração do trecho | 15–55 s | Ajustar por plataforma (TikTok prefere 21–34 s) |
| Detecção de silêncio | ativada | `--no-silence` para ir mais rápido |
| Pasta temporária | `/tmp/claude-shorts/` | Mudar se `/tmp` tiver pouco espaço — nada que acumule centenas de MB vai para `/tmp` (ver AGENTS.md) |

Ver também: `legendas-instagram` (texto legível), `reels-transicoes` (montagem cinematográfica), `reels-narrados` (narração), `stop-motion`, `qc`, `postados`, `master-criacao-imagem`.

## Enriquecimento operacional (13/12/2026)

### Cortar vídeo longo sem renderizar antes da escolha
1. Entrada é vídeo real da MiMi (live, rotina, depoimento autorizado); sem fonte, parar. Preflight completo antes de transcrever: duração, resolução, áudio não silencioso, espaço fora de /tmp para o que acumula.
2. Transcrição local com timestamps por palavra; limpeza de preenchimentos sem mudar timestamp nem sentido. Candidatos pontuados nas 5 dimensões e apresentados em tabela — nunca renderizar sem o dono escolher trechos, estilo e plataforma.
3. Corte em ponto natural de fala (nunca no meio da palavra), reframe 9:16 sem cortar rosto/produto, legenda no padrão `legendas-instagram` (bold, bloco/contorno, máx. 2 linhas, meio do quadro do produto).
4. Exportar Instagram primeiro; validar arquivo reproduzível, áudio presente, duração e codec antes de entregar. Instalação da fonte continua opt-in não rodado: só por ordem expressa, após revisar o que instala.

### Exemplo da casa
Aplicação tipo: live da Fabiana apresentando Lattafa Qaed Al Fursan (90ml, R$260, em estoque — conferir catálogo) vira candidato só se o trecho falado sustentar gancho+desfecho sozinho; preço citado na fala é reconferido no catálogo — divergiu ou esgotou, trecho não posta como está.

### Erros a evitar
- Inventar trecho, depoimento ou frase que a transcrição não tem; legenda "corredor" ilegível ou sobre o frasco.
- CTA proibido no fechamento, marca designer na fala mantida no corte, trecho já postado voltando igual (POSTADOS).
- Reencodar no corte quando é cópia de stream; temporário esquecido no disco.

### Aceite
Trechos aprovados antes do render, cortes limpos, legenda legível, export validado, metadados MiMi, POSTADOS registrado.

## Refinamento claude-shorts + ffmpeg-skill (auditados 14/12/2026)

Fonte 06 da imagem: `AgriciDaniel/claude-shorts` (MIT) — mesma fonte já adaptada nesta skill; auditoria confirmou sem evidência maliciosa, setup pesado (PyTorch/mediapipe) não instalar. Ganhos incorporados:
- **Rubrica de pontuação em 5 dimensões ponderadas** sobre a transcrição: força do gancho, coerência, emoção, densidade de valor, payoff. Apresentar 8–12 candidatos em tabela para aprovação antes de cortar.
- **Boundary snapping:** alinhar cortes a fronteiras de palavra/fim de frase/silêncio — nunca cortar no meio da palavra (timestamps por palavra do faster-whisper).
- Legenda palavra-a-palavra: estilos Bold/Clean aproveitáveis; **Bounce descartado (viola Regra 4)**.
- Da fonte 03 (`kajisho5/ffmpeg-skill`, MIT): legenda depois do crop, safe zone da UI do Reels (base/direita), verificar saída com números + folha de contato antes de entregar. Detalhe em `edicao-video`.

## Pastas e plano antes do corte
Projeto nasce com `bruto/ audio/ imagens-broll/ projeto/ final/`;
transcrição completa antes de qualquer corte e plano de edição em
texto aprovado antes de renderizar. Detalhe em `edicao-video`.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
