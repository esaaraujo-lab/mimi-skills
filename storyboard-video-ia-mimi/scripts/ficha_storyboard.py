#!/usr/bin/env python3
"""Ficha de storyboard MiMi (MIT). Uso: ficha_storyboard.py roteiro.json [saida.md]
JSON: {"titulo": "...", "cenas": [{"duracao": 3.0, "camera": "dolly in",
"acao": "...", "texto": "...", "audio": "...", "transicao": "dissolve"}]}"""
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
linhas = [f"# Storyboard — {d.get('titulo','sem título')}", ""]
t = 0.0
for i, c in enumerate(d["cenas"], 1):
    dur = float(c["duracao"])
    linhas += [f"## Cena {i} — {t:.1f}s a {t+dur:.1f}s",
               f"- Câmera: {c.get('camera','estático')}",
               f"- Ação: {c.get('acao','')}",
               f"- Texto em tela: {c.get('texto','(nenhum)')}",
               f"- Áudio: {c.get('audio','silêncio')}",
               f"- Transição: {c.get('transicao','corte seco')}", ""]
    t += dur
linhas.append(f"Duração total: {t:.1f}s em {len(d['cenas'])} cenas.")
out = "\n".join(linhas)
if len(sys.argv) > 2:
    open(sys.argv[2], "w", encoding="utf-8").write(out + "\n")
print(out)
