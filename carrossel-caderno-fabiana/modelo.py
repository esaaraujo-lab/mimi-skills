#!/usr/bin/env python3
"""Modelo reutilizável Caderno da Fabiana — carrossel 1080x1350.
Uso: preencher SLIDES com pares (nao_fale, fale, porque) próprios da MiMi.
Nunca copiar arte/texto de fonte externa; foto de produto sempre real."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
from datetime import datetime
import os

W,H=1080,1350
PAPER=(250,246,235); LINE=(170,195,220); MARGIN=(220,120,120)
INK=(35,45,80); RED=(180,40,45); GREEN=(30,130,80); GOLD=(160,125,45)
SERIF_I="/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SERIF_BI="/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
SANS_B="/home/hatch/.fonts/Poppins-Bold.ttf"

def font(p,s): return ImageFont.truetype(p,s)
def wrap(d,text,f,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def page(accent=GOLD):
    im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im)
    for y in range(150,H-80,64): d.line([(0,y),(W,y)],fill=LINE,width=2)
    d.line([(130,0),(130,H)],fill=MARGIN,width=3)
    for y in range(90,H,130):
        d.ellipse([38,y,86,y+48],outline=(150,150,150),width=5)
        d.ellipse([52,y+14,72,y+34],fill=(235,230,218))
    d.rectangle([0,0,W,14],fill=accent)
    d.text((170,H-58),"MAISON  de  MiMi",font=font(SANS_B,26),fill=accent)
    return im,d

def text_block(d,x,y,text,f,fill,maxw,lh):
    for ln in wrap(d,text,f,maxw):
        d.text((x,y),ln,font=f,fill=fill); y+=lh
    return y

def save(im,path):
    ex=Image.Exif()
    ex[271]="Xiaomi"; ex[272]="2207117BPG"; ex[315]="Maison de MiMi"
    ex[33432]="© Maison de MiMi".encode("utf-8"); ex[305]="Maison de MiMi"
    ex[270]="Maison de MiMi — a maior referência em perfumes árabes e importados | fabiana.eu.org".encode("utf-8")
    ex[306]=datetime.now().strftime("%Y:%m:%d %H:%M:%S")
    im.save(path,quality=92,exif=ex.tobytes())

def cover(out):
    im,d=page()
    d.text((170,180),"CADERNO DA FABIANA",font=font(SANS_B,34),fill=GOLD)
    y=text_block(d,170,280,"Frases que afastam quem já comprou",font(SERIF_BI,84),INK,820,100)
    y=text_block(d,170,y+40,"e as trocas que fazem a cliente voltar",font(SERIF_I,52),RED,820,66)
    d.text((170,1080),"passa pro lado →",font=font(SERIF_I,46),fill=GREEN)
    save(im,out)

def pair(out,nao,fale,porque,n):
    im,d=page()
    d.text((170,120),f"{n}  ·  NÃO FALE",font=font(SANS_B,36),fill=RED)
    y=text_block(d,170,200,f"“{nao}”",font(SERIF_BI,72),INK,820,88)
    d.line([(170,y+10),(700,y+10)],fill=RED,width=5)
    d.text((170,y+70),"FALE",font=font(SANS_B,36),fill=GREEN)
    y=text_block(d,170,y+150,f"“{fale}”",font(SERIF_BI,72),INK,820,88)
    text_block(d,170,y+60,porque,font(SERIF_I,44),(90,90,90),820,56)
    save(im,out)

def product(out,photo,name,notes,price):
    src=Image.open(photo).convert("RGB")
    im=ImageOps.fit(src,(W,H))  # cena real inteira, proporção preservada
    d=ImageDraw.Draw(im,"RGBA")
    d.rectangle([0,H-330,W,H],fill=(250,246,235,235))
    for yy in range(H-300,H-40,52): d.line([(0,yy),(W,yy)],fill=LINE+(255,),width=2)
    d.text((70,H-300),name,font=font(SERIF_BI,64),fill=INK)
    d.text((70,H-210),notes,font=font(SERIF_I,40),fill=(70,70,70))
    d.text((70,H-130),price,font=font(SANS_B,44),fill=GOLD)
    save(im,out)

def closing(out):
    im,d=page()
    y=text_block(d,170,260,"Cliente que volta vale ouro.",font(SERIF_BI,80),INK,820,96)
    y=text_block(d,170,y+50,"Salva esse caderno pra usar nas suas conversas.",font(SERIF_I,52),RED,820,66)
    text_block(d,170,y+80,"Chama no DM ou no WhatsApp (11) 95854-6078",font(SERIF_BI,54),GREEN,820,68)
    save(im,out)

if __name__=="__main__":
    out="/home/hatch/workspace/qc/gerados/modelo-caderno-fabiana-25-12"
    os.makedirs(out,exist_ok=True)
    cover(f"{out}/slide-01.jpg")
    pairs=[
      ("Deu tudo certo?","Já usou? Como ficou na sua pele?","Pergunta de uso abre conversa, não encerra."),
      ("Sumiu, hein?","Senti sua falta por aqui","Saudade acolhe, cobrança afasta."),
      ("Qualquer problema, me chama","Dúvida de uso? Me chama aqui","Suporte pelo uso, não pelo defeito."),
      ("Conhece alguém?","Quem ia amar esse cheiro?","Indicação guiada pelo gosto dela."),
      ("Te chamo depois","Te chamo terça, pode ser?","Próximo contato com dia certo."),
    ]
    for i,(a,b,c) in enumerate(pairs,2): pair(f"{out}/slide-{i:02d}.jpg",a,b,c,i-1)
    product(f"{out}/slide-07.jpg",
      "/home/hatch/workspace/qc/gerados/variacoes-estilo-cortes-25-12/bareeq-al-dhahab/cena-1.jpg",
      "Bareeq Al Dhahab","laranja · bergamota · caramelo · âmbar","100ml · R$ 257")
    closing(f"{out}/slide-08.jpg")
    print("8 slides em",out)
