import sys,pickle
sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont
from kits import K, hx
res,besoin=pickle.load(open('res.pkl','rb')); alt=pickle.load(open('alt.pkl','rb'))
clubs=['Montagnes','Bas-Sassandra','Comoé','Gôh-Djiboua','Lacs Nzi','Vallée du Bandama','Zanzan','Abidjan District','Riviera Stars','Lagunes Dabou','Kossou Sporting','Savanes Poro','Haut-Sassandra','Denguélé','Yamoussoukro','Woroba']
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
R={(r['dom'],r['ext']):r for r in res}
# 1) matrice
cs=46; lw=170; out=Image.new('RGB',(lw+cs*16+20,lw+cs*16+150),(250,250,248)); d=ImageDraw.Draw(out)
d.text((10,8),'Test des 120 confrontations (240 matchs aller/retour). Ligne = équipe qui reçoit (domicile), colonne = équipe qui se déplace.',fill='black',font=F(13))
d.text((10,28),'D = l\'équipe en déplacement garde son domicile · E = elle met son extérieur · fond : vert lisible, orange à surveiller ; G = gardien en tenue de remplacement',fill='black',font=F(12))
for i,c in enumerate(clubs):
    d.text((10,lw+i*cs+16),c,fill='black',font=F(12))
    t=Image.new('RGBA',(lw-20,16),(0,0,0,0)); ImageDraw.Draw(t).text((0,0),c,fill='black',font=F(12)); t=t.rotate(90,expand=True); out.paste(t,(lw+i*cs+15,30+8),t)
for i,h in enumerate(clubs):
    for j,a in enumerate(clubs):
        x,y=lw+j*cs,lw+i*cs
        if h==a: d.rectangle([x,y,x+cs-2,y+cs-2],fill=(200,200,200)); continue
        r=R[(h,a)]; gks=[k for k,v in r.items() if k.startswith('gk') and v<15]
        col=(120,190,120) if r['champ']>=22 else (240,170,60)
        d.rectangle([x,y,x+cs-2,y+cs-2],fill=col)
        d.text((x+6,y+6),'E' if r['tenue_ext']=='ext' else 'D',fill='black',font=F(16))
        if gks: d.text((x+24,y+22),'G',fill=(160,0,0),font=F(15))
out.save('matrice_120.png')
# 2) planche des cas critiques sur pelouse
def sprite(kit,W=90):
    spec=K[kit[0]][kit[1]]
    if spec[0] is None:
        sh=Image.open(K['Comoé']['gk'][0]).convert('RGBA'); a=sh.split()[3]
        fill=Image.new('RGBA',sh.size,hx(spec[3][0][0])+(255,)); fill.putalpha(a); sh=fill
    else: sh=Image.open(spec[0]).convert('RGBA')
    return build(sh,hx(spec[1]),hx(spec[2]),W)
def build(sh,shorts,socks,W):
    sh=sh.crop(sh.getbbox()); sh=sh.resize((W,int(W*sh.height/sh.width)))
    H=sh.height; img=Image.new('RGBA',(W,H+int(W*0.85)),(0,0,0,0)); dd=ImageDraw.Draw(img)
    dd.rectangle([W*0.24,H-6,W*0.76,H+W*0.33],fill=shorts)
    dd.rectangle([W*0.29,H+W*0.36,W*0.45,H+W*0.82],fill=socks); dd.rectangle([W*0.55,H+W*0.36,W*0.71,H+W*0.82],fill=socks)
    img.alpha_composite(sh,(0,0)); return img
def altsprite(club,W=90):
    c1,c2={'argent / noir':('#e8edf2','#1d1d1d'),'bleu ciel / noir':('#4fc3ff','#1d1d1d'),'orange fluo / noir':('#ff7a00','#1d1d1d'),'rose / noir':('#ff2d95','#1d1d1d'),'violet / blanc':('#a90bfa','#ffffff'),'lime / noir':('#a6ff00','#1d1d1d')}[ALT[club]]
    sh=Image.open(K['Comoé']['gk'][0]).convert('RGBA'); a=sh.split()[3]
    f=Image.new('RGBA',sh.size,hx(c1)+(255,)); dd=ImageDraw.Draw(f); dd.rectangle([0,int(sh.height*0.55),sh.width,int(sh.height*0.75)],fill=hx(c2)); f.putalpha(a)
    return build(f,hx(c2),hx(c1),W)
ALT={k:v[0] for k,v in alt.items()}; ALT['Zanzan']='argent / noir'
cas=[('Zanzan','Abidjan District','champ à surveiller'),('Yamoussoukro','Haut-Sassandra','champ à surveiller'),('Abidjan District','Savanes Poro','les 2 gardiens changent'),
('Bas-Sassandra','Zanzan','gardien Zanzan change'),('Riviera Stars','Zanzan','gardien Zanzan change'),('Denguélé','Montagnes','duel de gardiens lime'),
('Comoé','Haut-Sassandra','duel de gardiens cyan'),('Gôh-Djiboua','Lagunes Dabou','duel de gardiens violet'),('Kossou Sporting','Vallée du Bandama','duel de gardiens menthe'),('Bas-Sassandra','Yamoussoukro','duel de gardiens rose')]
rowh=170; P=Image.new('RGB',(1180,40+rowh*len(cas)),(47,106,58)); d=ImageDraw.Draw(P)
for x in range(0,1180,118): d.rectangle([x,0,x+58,P.height],fill=(39,92,50))
d.text((10,10),'Cas critiques, sur la couleur de pelouse du jeu. Ordre : gardien dom · joueurs dom · joueurs ext · gardien ext, puis la même chose en petit',fill='white',font=F(13))
for i,(h,a,lab) in enumerate(cas):
    r=R[(h,a)]; y=40+i*rowh
    gh=altsprite(h) if any(o==a for o,_,_,_ in besoin.get(h,[]) ) and (r['gk_dom_vs_adv']<15 or r['gk_dom_vs_siens']<15) else sprite((h,'gk'))
    ga=altsprite(a) if (r['gk_ext_vs_adv']<15 or r['gk_ext_vs_siens']<15 or r['gk_vs_gk']<10) else sprite((a,'gk'))
    seq=[gh,sprite((h,r['tenue_dom'])),sprite((a,r['tenue_ext'])),ga]
    x=10
    for s in seq: t=s.resize((60,int(60*s.height/s.width))); P.paste(t,(x,y),t); x+=70
    x+=20
    for s in seq: t=s.resize((22,int(22*s.height/s.width))); P.paste(t,(x,y+40),t); x+=26
    d.text((x+20,y+30),f'{h} ({r["tenue_dom"]}) – {a} ({r["tenue_ext"]})',fill='white',font=F(14)); d.text((x+20,y+52),lab+f' · champ {r["champ"]}',fill='white',font=F(13))
P.save('cas_critiques.png'); print('ok')