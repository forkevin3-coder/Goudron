import sys; sys.path.insert(0,'.')
from PIL import Image, ImageDraw
from metrique import dE00
from kits import hx, K
V='../maillots_travail_v2'; N='../maillots_recus/lot_10-16_ecusson_corrige'
def build(path,shorts,socks,W):
    sh=Image.open(path).convert('RGBA'); sh=sh.crop(sh.getbbox()); sh=sh.resize((W,int(W*sh.height/sh.width)),Image.LANCZOS)
    H=sh.height; img=Image.new('RGBA',(W,H+int(W*0.85)),(0,0,0,0)); dd=ImageDraw.Draw(img)
    dd.rectangle([W*0.24,H-1,W*0.76,H+W*0.33],fill=shorts)
    dd.rectangle([W*0.29,H+W*0.36,W*0.45,H+W*0.82],fill=socks); dd.rectangle([W*0.55,H+W*0.36,W*0.71,H+W*0.82],fill=socks)
    img.alpha_composite(sh,(0,0)); return img
def part(img,pitch):
    P=hx(pitch); px=[p for p in img.getdata() if p[3]>128]
    cache={}; n=0
    for p in px:
        k=p[:3]
        if k not in cache: cache[k]=dE00(k,P)>=15
        n+=cache[k]
    return n/len(px)
T=[('Haut-Sassandra domicile v1 (DA)',N+'/13_Haut-Sassandra_Marahoue_domicile.png','#3f8a3a','#3f8a3a'),
   ('Haut-Sassandra domicile v2',V+'/13_Haut-Sassandra_Marahoue_domicile_v2.png','#f4f1e8','#f4f1e8'),
   ('Yamoussoukro domicile v1 (DA)',N+'/15_Yamoussoukro_District_domicile.png','#1f6b3a','#1f6b3a'),
   ('Yamoussoukro domicile v2',V+'/15_Yamoussoukro_District_domicile_v2.png','#1f6b3a','#1f6b3a'),
   ('Yamoussoukro domicile v3',V+'/15_Yamoussoukro_District_domicile_v3.png','#f4f1e8','#f4f1e8')]
pitches=['#2f6a3a','#275c32','#2c6642','#306e47']
print('tenue'.ljust(34),' '.join(p.rjust(16) for p in pitches))
for nom,f,s,c in T:
    row=[]
    for W in (512,30):
        img=build(f,hx(s),hx(c),W); row.append([part(img,p) for p in pitches])
    print(nom.ljust(34),' '.join(f'{a*100:5.0f}% / {b*100:3.0f}%'.rjust(16) for a,b in zip(*row)))
print('(grande taille / taille joueur 30 px)')