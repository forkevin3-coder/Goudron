import sys,pickle
sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont
from kits import K, hx
from visibilite import build as vbuild
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
out3,matchs=pickle.load(open('alt3.pkl','rb'))
pal={'argent':'#e8edf2','noir':'#1d1d1d','blanc':'#ffffff','anthracite':'#4a4f55','rouge fluo':'#ff1a1a','bleu ciel':'#4fc3ff','jaune fluo':'#ffe600','orange fluo':'#ff7a00','violet':'#a90bfa','lime':'#a6ff00','rose':'#ff2d95','cyan':'#00e5ff','bleu électrique':'#0060ff','menthe':'#00ff85','magenta':'#ff00e6','corail':'#ff3157','turquoise':'#00f0c8','marine':'#14365c'}
TPL=K['Comoé']['gk'][0]
def kit(club,k,W):
    spec=K[club][k]
    if spec[0] is None:
        sh=Image.open(TPL).convert('RGBA'); a=sh.split()[3]; f=Image.new('RGBA',sh.size,hx(spec[3][0][0])+(255,)); f.putalpha(a)
        p='/tmp/_x.png'; 
        return build_img(f,hx(spec[1]),hx(spec[2]),W)
    return vbuild(spec[0],hx(spec[1]),hx(spec[2]),W)
def build_img(sh,shorts,socks,W):
    sh=sh.crop(sh.getbbox()); sh=sh.resize((W,int(W*sh.height/sh.width)),Image.LANCZOS)
    H=sh.height; img=Image.new('RGBA',(W,H+int(W*0.85)),(0,0,0,0)); dd=ImageDraw.Draw(img)
    dd.rectangle([W*0.24,H-1,W*0.76,H+W*0.33],fill=shorts); dd.rectangle([W*0.29,H+W*0.36,W*0.45,H+W*0.82],fill=socks); dd.rectangle([W*0.55,H+W*0.36,W*0.71,H+W*0.82],fill=socks)
    img.alpha_composite(sh,(0,0)); return img
def altkit(club,W):
    n=out3[club][0].split(' (')[0]; a,b=[x.strip() for x in n.split('/')]
    sh=Image.open(TPL).convert('RGBA'); al=sh.split()[3]; f=Image.new('RGBA',sh.size,hx(pal[a])+(255,)); d=ImageDraw.Draw(f)
    half='moitié' in out3[club][0]
    if half: d.rectangle([0,0,sh.width//2,sh.height],fill=hx(pal[b]))
    else: d.rectangle([0,0,sh.width,int(sh.height*0.30)],fill=hx(pal[b]))
    f.putalpha(al); return build_img(f,hx(pal[b]),hx(pal[a]),W)
def brown3(W):
    sh=Image.open(K['Haut-Sassandra']['ext'][0]).convert('RGBA'); px=sh.load()
    for y in range(sh.height):
        for x in range(sh.width):
            p=px[x,y]
            if p[3]>0 and p[0]>200 and p[1]>200 and p[2]>190: px[x,y]=hx('#9a6a3a')+(p[3],)
    return build_img(sh,hx('#9a6a3a'),hx('#9a6a3a'),W)
# A) clubs verts sur 4 pelouses, taille joueur 30 px et 60 px
pit=['#2f6a3a','#275c32','#2c6642','#306e47']
A=Image.new('RGB',(4*300,60+2*170),(255,255,255)); d=ImageDraw.Draw(A)
d.text((8,8),'Clubs verts corrigés sur les 4 verts de pelouse du jeu (CSS #2f6a3a, #275c32 ; terrain de match #2c6642, #306e47). Tailles 60 px et 30 px.',fill='black',font=F(12))
for i,p in enumerate(pit):
    d.rectangle([i*300,30,i*300+299,A.height],fill=hx(p)); d.text((i*300+6,34),p,fill='white',font=F(12))
    for r,(c,lab) in enumerate((('Haut-Sassandra','Haut-Sassandra v2'),('Yamoussoukro','Yamoussoukro v3'))):
        y=60+r*170; x=i*300+10
        for W in (60,30):
            for k in ('dom','gk'):
                s=kit(c,k,W); A.paste(s,(x,y+(0 if W==60 else 40)),s); x+=W+10
        d.text((i*300+190,y+60),lab,fill='white',font=F(11))
A.save('verts_4_pelouses.png')
# B) matchs sensibles et variantes de gardiens
rows=[('Zanzan reçoit Abidjan — exception : Zanzan en extérieur bordeaux',[('k','Zanzan','gk'),('k','Zanzan','ext'),('k','Abidjan District','dom'),('k','Abidjan District','gk')]),
('Abidjan reçoit Zanzan — règle normale',[('k','Abidjan District','gk'),('k','Abidjan District','dom'),('k','Zanzan','ext'),('k','Zanzan','gk')]),
('Haut-Sassandra reçoit Yamoussoukro — extérieur actuel : conflit',[('k','Haut-Sassandra','gk'),('k','Haut-Sassandra','dom'),('k','Yamoussoukro','ext'),('k','Yamoussoukro','gk')]),
('Yamoussoukro reçoit Haut-Sassandra — 3e tenue brune proposée',[('k','Yamoussoukro','gk'),('k','Yamoussoukro','dom'),('b',None,None),('k','Haut-Sassandra','gk')])]
order=['Zanzan','Abidjan District','Savanes Poro','Denguélé','Montagnes','Yamoussoukro','Bas-Sassandra','Haut-Sassandra','Comoé','Lagunes Dabou','Gôh-Djiboua','Kossou Sporting','Vallée du Bandama']
for c in order:
    for h,a,kh,ka in sorted(matchs[c]):
        rows.append((f'{h} ({kh}) – {a} ({ka}) · gardien {c} en variante {out3[c][0]} · écart min {out3[c][1]:.1f}',
            [('a' if h==c or (h in matchs and (h,a,kh,ka) in matchs[h]) else 'k',h,'gk'),('k',h,kh),('k',a,ka),('a' if a==c or (a in matchs and (h,a,kh,ka) in matchs[a]) else 'k',a,'gk')]))
rh=96; B=Image.new('RGB',(1200,30+rh*len(rows)),(47,106,58)); d=ImageDraw.Draw(B)
for x in range(0,1200,120): d.rectangle([x,0,x+59,B.height],fill=(39,92,50))
d.text((8,8),'Matchs sensibles et variantes de gardiens, sur la pelouse du jeu. Ordre : gardien dom · joueurs dom · joueurs ext · gardien ext (grand puis 30 px)',fill='white',font=F(12))
for i,(lab,items) in enumerate(rows):
    y=30+i*rh; x=8
    sp=[]
    for t,c,k in items:
        sp.append(brown3 if t=='b' else (lambda W,c=c:altkit(c,W)) if t=='a' else (lambda W,c=c,k=k:kit(c,k,W)))
    for f in sp: s=f(40); B.paste(s,(x,y),s); x+=46
    x+=12
    for f in sp: s=f(20); B.paste(s,(x,y+28),s); x+=24
    d.text((x+12,y+30),lab,fill='white',font=F(12))
B.save('matchs_sensibles_variantes.png'); print(len(rows))