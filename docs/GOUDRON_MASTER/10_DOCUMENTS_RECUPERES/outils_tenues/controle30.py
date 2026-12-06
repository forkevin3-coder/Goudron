import sys; sys.path.insert(0,'.')
from PIL import Image
from collections import Counter
from kits import K, hx
from metrique import D2, dE00
from visibilite import build, part
pit=['#2f6a3a','#275c32','#2c6642','#306e47']
def spr(c,k,W): s=K[c][k]; return build(s[0],hx(s[1]),hx(s[2]),W)
def sil_img(img):
    px=[p[:3] for p in img.getdata() if p[3]>128]; c=Counter((r//20*20+10,g//20*20+10,b//20*20+10) for r,g,b in px)
    tot=len(px); out=[]
    for col,n in c.most_common(8):
        if n/tot<0.05: break
        grp=[p for p in px if (p[0]//20*20+10,p[1]//20*20+10,p[2]//20*20+10)==col]
        out.append((tuple(sum(q[i] for q in grp)//len(grp) for i in range(3)),n/tot))
    return out
print('Part visible sur pelouse à 30 px :')
for c,k,lab in [('Haut-Sassandra','tr','Haut-Sassandra 3e tenue brune'),('Haut-Sassandra','dom','Haut-Sassandra domicile v2'),('Yamoussoukro','dom','Yamoussoukro domicile v3'),
                ('Haut-Sassandra','gk','Gardien Haut-Sassandra (short cyan)'),('Yamoussoukro','gk','Gardien Yamoussoukro (short rose)')]:
    im=spr(c,k,30); print(f'  {lab:38s}',' '.join(f'{p}: {part(im,p)*100:3.0f} %' for p in pit))
a=sil_img(spr('Haut-Sassandra','tr',30)); b=sil_img(spr('Yamoussoukro','dom',30))
print('Écart Haut-Sassandra 3e / Yamoussoukro domicile, mesuré sur les silhouettes de 30 px :',round(D2(a,b),1))
a2=sil_img(spr('Haut-Sassandra','tr',512)); b2=sil_img(spr('Yamoussoukro','dom',512))
print('Même mesure en grande taille :',round(D2(a2,b2),1))
for g in [('Haut-Sassandra','gk'),('Yamoussoukro','gk')]:
    for o in [('Haut-Sassandra','tr'),('Yamoussoukro','dom')]:
        print(f'  gardien {g[0]} vs {o[0]} {o[1]} (30 px, maillots):', round(D2(sil_img(spr(*g,30)),sil_img(spr(*o,30))),1))