import sys
from PIL import Image, ImageFilter
C,W=sys.argv[1:3]
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
G=hx('#3f8a3a'); BR=hx('#9a6a3a'); CR=hx('#f4f1e8')
CREST=(570,208,696,334)
def inc(x,y): return CREST[0]<=x<=CREST[2] and CREST[1]<=y<=CREST[3]
def mix(t,a,b): return tuple(round(a[i]*(1-t)+b[i]*t) for i in range(3))
def proj(p,A,B):
    v=[B[i]-A[i] for i in range(3)]; w=[p[i]-A[i] for i in range(3)]
    t=sum(a*b for a,b in zip(v,w))/sum(a*a for a in v); d=sum((w[i]-t*v[i])**2 for i in range(3))**0.5
    return t,d
im=Image.open(f'{C}/13_Haut-Sassandra_Marahoue_domicile.png').convert('RGBA'); px=im.load()
mask=Image.new('L',im.size,0); mp=mask.load()
for y in range(380,820):
    for x in range(300,730):
        p=px[x,y]
        if p[3]==255 and sum((a-b)**2 for a,b in zip(p[:3],G))**0.5>10: mp[x,y]=255
mask=mask.filter(ImageFilter.MaxFilter(15)); mp=mask.load()
for y in range(im.height):
    for x in range(im.width):
        p=px[x,y]
        if p[3]==0 or inc(x,y): continue
        if mp[x,y] and 280<=x<=746: px[x,y]=CR+(255,); continue
        t,d=proj(p[:3],G,BR)          # vert -> brun ; brun (contours, finitions) -> crème
        if d<30 and -0.1<=t<=1.1:
            t=max(0,min(1,t)); px[x,y]=mix(t,BR,CR)+(p[3],)
im.save(f'{W}/13_Haut-Sassandra_Marahoue_troisieme.png'); print('ok')