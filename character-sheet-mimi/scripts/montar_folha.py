#!/usr/bin/env python3
"""Folha de personagem/produto MiMi (MIT). Grade numerada de fotos reais.
Uso: montar_folha.py saida.jpg foto1.jpg [foto2.jpg ...] [--rotulos "a,b,c"]"""
import math, sys
from PIL import Image, ImageDraw
args = sys.argv[1:]
rotulos = []
if "--rotulos" in args:
    i = args.index("--rotulos"); rotulos = args[i+1].split(","); args = args[:i]
saida, fotos = args[0], args[1:]
lado, cols = 512, min(4, len(fotos))
rows = math.ceil(len(fotos) / cols)
folha = Image.new("RGB", (cols*lado, rows*lado), (245, 240, 232))
d = ImageDraw.Draw(folha)
for n, caminho in enumerate(fotos):
    im = Image.open(caminho).convert("RGB")
    im.thumbnail((lado, lado))
    x, y = (n % cols)*lado, (n//cols)*lado
    folha.paste(im, (x+(lado-im.width)//2, y+(lado-im.height)//2))
    d.rectangle([x+8, y+8, x+44, y+44], fill=(20, 20, 20))
    d.text((x+18, y+16), str(n+1), fill=(255, 255, 255))
    if n < len(rotulos):
        d.text((x+12, y+lado-28), rotulos[n], fill=(20, 20, 20))
folha.save(saida, quality=90)
print(f"{saida}: {len(fotos)} painéis {cols}x{rows}")
