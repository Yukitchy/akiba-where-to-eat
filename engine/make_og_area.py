#!/usr/bin/env python3
"""エリア別 SNSカード og.png(1200x630)。写真モザイク＋中央パネル(ロゴ・Where to <kind> in・地名)。
使い方: python3 engine/make_og_area.py <area-label> <kind eat|buy|drink> <out.png> <img1> <img2> ...  (写真は18枚に足りなければ寄りで繰り返す)"""
import sys,random,pathlib
from PIL import Image,ImageDraw,ImageFont
R=pathlib.Path(__file__).resolve().parent.parent
P,K='#F1EFEA','#121212'; COL={'eat':'#1B8A3F','buy':'#2F6FDB','drink':'#F4B223'}; ON={'eat':P,'buy':P,'drink':K}
AB='/System/Library/Fonts/Supplemental/Arial Black.ttf'
def cover(img,w,h):
    r=max(w/img.width,h/img.height); img=img.resize((int(img.width*r)+1,int(img.height*r)+1),Image.LANCZOS)
    x=(img.width-w)//2; y=(img.height-h)//2; return img.crop((x,y,x+w,y+h))
def build(label,kind,files,out):
    random.seed(7); fs=list(files); random.shuffle(fs); ts=[]
    for k in range(18):
        im=Image.open(fs[k%len(fs)]).convert('RGB'); rep=k//len(fs)
        if rep: w,h=im.size; z=1+.35*rep; cw,ch=int(w/z),int(h/z); x=(w-cw)*(.2 if rep%2 else .8); y=(h-ch)*.5; im=im.crop((int(x),int(y),int(x)+cw,int(y)+ch))
        ts.append(im)
    im=Image.new('RGB',(1200,630),P); n=0
    for r in range(3):
        for c in range(6): im.paste(cover(ts[n],196,206),(c*200+2,r*210+2)); n+=1
    d=ImageDraw.Draw(im); d.rounded_rectangle((170,60,1030,570),radius=18,fill=P,outline=K,width=5)
    logo=Image.open(pathlib.Path.home()/'area-eats/brand/eatmap-logo-1line-green.png' if kind=='eat' else R/'brand'/f'logo-{kind}-1line.png' if (R/'brand'/f'logo-{kind}-1line.png').exists() else R/'brand'/'logo-eat-1line.png').convert('RGBA')
    l=logo.resize((580,int(logo.height*580/logo.width)),Image.LANCZOS); im.paste(l,(600-l.width//2,74),l)
    d.text((600,330),f'Where to {kind} in',font=ImageFont.truetype(AB,44),fill=K,anchor='mm')
    fc=ImageFont.truetype(AB,58); cw=d.textlength(label,font=fc)+76; ch=96; cy=414
    d.rounded_rectangle((600-cw/2,cy-ch/2,600+cw/2,cy+ch/2),radius=ch//2,fill=COL[kind],outline=K,width=7); d.text((600,cy-3),label,font=fc,fill=ON[kind],anchor='mm')
    d.text((600,520),'EAT MAP' if kind=='eat' else f'{kind.upper()} MAP',font=ImageFont.truetype(AB,22),fill='#6B6B6B',anchor='mm')
    im.save(out,optimize=True); print('ok',out)
if __name__=='__main__': build(sys.argv[1],sys.argv[2],sys.argv[4:],sys.argv[3])
