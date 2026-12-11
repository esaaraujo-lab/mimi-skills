---
name: instagram-claude-reels
description: Escrever um Reel da MiMi — gancho em 2 segundos, roteiro falado, beat sheet cronometrado, na voz da Fabiana. Use quando for criar reel, gancho ou roteiro de vídeo curto.
---

# Reels — instagram-claude/reels

> Fundação: `mimi-criativos/BRAND-CONTEXT.md` + `qc` + `legendas-instagram`. Fonte: `ig-reel` do pacote do Claude (26 fórmulas de gancho + scripts), adaptada. Execução de vídeo: `reels-narrados` e `reels-transicoes` — esta skill é o roteiro, não a montagem.

## 1. Antes de escrever

1. **Voz:** a Fabiana fala em 1ª pessoa, como quem testou na pele. Roteiro na voz errada é inutilizável — ela tem que falar em voz alta.
2. **Ganchos:** ler `reels/hooks.json` (26 fórmulas, cada uma com modelo, exemplo preenchido, versão na tela, para que serve e como estraga). Quatro estão lá porque apareciam em ganchos reais, não porque completavam um padrão.
3. **Se a ideia é fraca, não encha.** Pergunte em 1 lote: o que aconteceu, com quem, e o que custou ou rendeu. Um Reel precisa de 1 coisa específica e verdadeira.
4. **Banco da casa:** `ganchos-virais` (33 ganchos com prova, G1–G33) vale por cima das 26 fórmulas genéricas — o gancho da MiMi sai de lá primeiro.

## 2. A forma

Um Reel é decidido nos 2 primeiros segundos e mantido nos 5 seguintes.

```
0:00–0:02  GANCHO   a afirmação. Linha falada e linha na tela,
                    escritas separadas. Movimento no 1º frame,
                    nunca rosto parado.
0:02–0:07  O MOTIVO por que isso importa para quem assiste. 1 linha.
0:07–...   CORPO    1 ideia por batida; o quadro muda a cada batida.
ÚLTIMOS 3s DESFECHO entregue o que o gancho prometeu, depois o
                    pedido único.
ÚLTIMA LINHA LOOP   ecoe 1 palavra do gancho para o replay cair bem.
```

Duração de trabalho: 15 a 45 segundos. Abaixo de 7 s o loop infla e nada mais; até 3 min existe, quase ninguém deve usar.

## 3. Ferramentas (rodam local, sem pagar nada)

```bash
python3 ~/workspace/custom-skills/instagram-claude/reels/hookscore.py ganchos.txt
python3 ~/workspace/custom-skills/instagram-claude/reels/hookscore.py --hook "uma linha"
python3 ~/workspace/custom-skills/instagram-claude/reels/beats.py roteiro.txt --target 30
```

`hookscore.py` ranqueia opções de gancho por 5 heurísticas locais (dizível em <3 s, marcador concreto, algo em jogo, entrega na frente, público definido) — não é previsor de views (AUC 0,83 separando gancho real de ruim). `beats.py` vira o roteiro em beat sheet cronometrado e sinaliza: gancho passando de 3 s, batida longa demais para segurar, sequência sem nada concreto, duração fora do alvo.

## 4. Regras da MiMi no reel

- **Sem movimento de balanço nem tremendo** (Regra nº 4) — nada de vai-e-vem lateral nem tremor; só movimento suave e contínuo. Velocidade padrão 0,75x.
- **Texto nunca nu sobre a foto** — bloco amarelo #FFF3C6, contorno ou faixa (`legendas-instagram`: corpo mínimo 40 px a 720x1280, bold).
- **Nunca escrever texto na imagem gerada** (Regra nº 0); texto é composto na montagem.
- **Sem marca de designer; sem preço se esgotado;** 1 pedido só (salvar/marcar amiga/WhatsApp); nada de "comenta X".
- Narração: voz clonada da Fabiana (MiniMax, conta pessoal, autorização dada 02/12) — ver `reels-narrados`.

## 5. O que NÃO fazer

- Gancho genérico ou promessa que o reel não entrega.
- Roteiro sem 1 coisa específica e verdadeira.
- Batida sem mudança de quadro; hook falado depois de 3 s.
- Transição que treme/balança (vetadas em `reels-transicoes`).

Ver também: `reels-narrados`, `reels-transicoes`, `stop-motion`, `viral-mundial`, `ganchos-virais`.
