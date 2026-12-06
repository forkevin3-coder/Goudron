import sys,json; sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont
from kits import K, hx
from visibilite import build
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
FB=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
rows={(r['domicile'],r['exterieur']):r for r in json.load(open('final_rows_22.json'))}
cas=[('Zanzan','Woroba'),('Woroba','Zanzan'),('Riviera Stars','Lagunes Dabou'),('Lagunes Dabou','Riviera Stars'),('Montagnes','Abidjan District'),('Abidjan District','Montagnes'),('Vallée du Bandama','Woroba'),('Woroba','Vallée du Bandama')]
pit=['#2f6a3a','#275c32','#2c6642','#306e47']
def sp(c,k,W): s=K[c][k]; return build(s[0],hx(s[1]),hx(s[2]),W)
W=1500; head=330; rh=118; Hh=head+40+rh*len(cas)+50
o=Image.new('RGB',(W,Hh),(250,250,248)); d=ImageDraw.Draw(o)
d.text((12,8),'GOUDRON — Contrôle final : gardiens v3 (Savanes, Lagunes) et les 8 matchs encore sous 22',fill='black',font=FB(16))
x=12
for c,l in (('Savanes Poro','Savanes'),('Lagunes Dabou','Lagunes')):
    for k,lab in (('gk','gardien v3'),('dom','joueurs domicile'),('ext','joueurs extérieur')):
        d.rectangle([x,36,x+220,36+270],fill=hx('#2f6a3a'))
        im=sp(c,k,150); o.paste(im,(x+35,46),im); d.text((x+6,288),f'{l} — {lab}',fill='white',font=F(12)); x+=230
    x+=20
y0=head+20
d.text((12,y0),'Chaque ligne : gardien dom · joueurs dom · joueurs ext · gardien ext, à 30 px, sur les 4 verts de pelouse du jeu (#2f6a3a, #275c32, #2c6642, #306e47).',fill='black',font=F(12))
lab={'gh_adv':'gardien dom / joueurs ext','gh_siens':'gardien dom / ses joueurs','ga_adv':'gardien ext / joueurs dom','ga_siens':'gardien ext / ses joueurs','gg':'gardien / gardien'}
for i,(h,a) in enumerate(cas):
    r=rows[(h,a)]; y=y0+22+i*rh
    seq=[(h,r['gardien_dom']),(h,r['tenue_dom']),(a,r['tenue_ext']),(a,r['gardien_ext'])]
    for j,p in enumerate(pit):
        bx=12+j*170; d.rectangle([bx,y,bx+165,y+rh-8],fill=hx(p))
        for t,(c,k) in enumerate(seq):
            im=sp(c,k,30); o.paste(im,(bx+8+t*39,y+28),im)
    tx=12+4*170+14; vals={k:r[k] for k in lab}; kmin=min(vals,key=vals.get)
    d.text((tx,y+4),f'{h} (domicile) – {a} ({"domicile" if r["tenue_ext"]=="dom" else "extérieur"})',fill='black',font=FB(13))
    items=list(vals.items())
    d.text((tx,y+24),'   '.join(f'{lab[k]} : {str(v).replace(".",",")}' for k,v in items[:3]),fill='black',font=F(11))
    d.text((tx,y+42),'   '.join(f'{lab[k]} : {str(v).replace(".",",")}' for k,v in items[3:]),fill='black',font=F(11))
    d.text((tx,y+62),f'Écart minimal : {str(vals[kmin]).replace(".",",")} ({lab[kmin]}) — '+('au moins 15 : pas de conflit' if vals[kmin]>=15 else 'CONFLIT'),fill=(180,90,0),font=FB(12))
d.text((12,Hh-28),'Seuils : moins de 15 = conflit · 15 à 22 = sous le seuil de confort · 22 et plus = lisible. Écart de couleur perçu (ΔE 2000) entre maillots, pondéré par la surface.',fill='black',font=F(11))
o.save('../tests_match/planche_8_matchs_finale.png'); print(o.size)