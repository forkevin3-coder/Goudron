import sys
from PIL import Image, ImageFilter
C,W=sys.argv[1:3]
CR=(0xf4,0xf1,0xe8)
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def on_seg(p,A,B,tol=16):
    v=[B[i]-A[i] for i in range(3)]; w=[p[i]-A[i] for i in range(3)]
    t=sum(a*b for a,b in zip(v,w))/sum(a*a for a in v)
    if t<-0.05 or t>1.05: return False
    return sum((w[i]-t*v[i])**2 for i in range(3))**0.5<tol
CREST=(570,208,696,334)
def increst(x,y): return CREST[0]<=x<=CREST[2] and CREST[1]<=y<=CREST[3]
# --- Haut-Sassandra domicile v2
G=hx('#3f8a3a'); BR=hx('#9a6a3a')
im=Image.open(f'{C}/13_Haut-Sassandra_Marahoue_domicile.png').convert('RGBA'); px=im.load()
# motif : pixels du zigzag (ni vert, ni contour brun, dans le torse)
mask=Image.new('L',im.size,0); mp=mask.load()
for y in range(380,820):
    for x in range(300,730):
        p=px[x,y]
        if p[3]==255 and not on_seg(p[:3],G,G,10) and not increst(x,y): mp[x,y]=255
mask=mask.filter(ImageFilter.MaxFilter(17))
mp=mask.load()
for y in range(im.height):
    for x in range(im.width):
        p=px[x,y]
        if p[3]==0 or increst(x,y): continue
        sleeve=(x<278 or x>746) and y<442
        yoke=y<196
        if (sleeve or yoke) and on_seg(p[:3],G,CR): px[x,y]=CR+(p[3],)
        elif mp[x,y] and 280<=x<=746: px[x,y]=BR+(255,)
# bande crème basse (large élément crème)
for y in range(812,858):
    for x in range(280,747):
        p=px[x,y]
        if p[3]==255 and on_seg(p[:3],G,CR): px[x,y]=CR+(255,)
im.save(f'{W}/13_Haut-Sassandra_Marahoue_domicile_v2.png')
# --- Yamoussoukro domicile v3 (à partir du fichier corrigé)
G=hx('#1f6b3a')
im=Image.open(f'{C}/15_Yamoussoukro_District_domicile.png').convert('RGBA'); px=im.load()
for y in range(im.height):
    for x in range(im.width):
        p=px[x,y]
        if p[3]==0 or increst(x,y): continue
        zone=((x<278 or x>746) and y<442) or y<200 or (376<=y<=440 and 270<=x<=754) or (812<=y<=858 and 270<=x<=754)
        if zone and on_seg(p[:3],G,CR): px[x,y]=CR+(p[3],)
im.save(f'{W}/15_Yamoussoukro_District_domicile_v3.png')
print('ok')