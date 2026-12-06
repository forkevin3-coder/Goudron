import sys, math
from PIL import Image, ImageDraw
C,W=sys.argv[1:3]
OUT=(0x13,0x20,0x2b)
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def near(a,b,t): return sum((x-y)**2 for x,y in zip(a,b))**0.5<t
CREST=(568,206,698,336)
def prepare(n,base):
    im=Image.open(f'{C}/{n}_gardien.png').convert('RGBA'); px=im.load()
    for y in range(150,869):
        for x in range(280,747):
            if CREST[0]<=x<=CREST[2] and CREST[1]<=y<=CREST[3]: continue
            p=px[x,y]
            if p[3]==255 and not near(p[:3],OUT,60): px[x,y]=base+(255,)
    return im
def apply(im,base,layer):
    px=im.load(); lp=layer.load()
    for y in range(im.height):
        for x in range(im.width):
            l=lp[x,y]
            if l[3]==0: continue
            if CREST[0]<=x<=CREST[2] and CREST[1]<=y<=CREST[3]: continue
            p=px[x,y]
            if p[3]==255 and near(p[:3],base,8):
                a=l[3]/255; px[x,y]=tuple(round(l[i]*a+p[i]*(1-a)) for i in range(3))+(255,)
    return im
def arcband(d,cx,cy,rx,ry,a0,a1,w,fill,steps=60):
    pts_o=[];pts_i=[]
    for k in range(steps+1):
        t=math.radians(a0+(a1-a0)*k/steps)
        pts_o.append((cx+rx*math.cos(t),cy+ry*math.sin(t))); pts_i.append((cx+(rx-w)*math.cos(t),cy+(ry-w)*math.sin(t)))
    d.polygon(pts_o+pts_i[::-1],fill=fill)
def L(): 
    lay=Image.new('RGBA',(1024,1024),(0,0,0,0)); return lay,ImageDraw.Draw(lay)

def lagunes(sec):
    lay,d=L()
    # deux coques de pirogue : larges croissants
    arcband(d,512,470,330,250,20,160,70,sec+(255,))
    arcband(d,512,620,300,230,25,155,46,sec+(255,))
    # proue / poupe relevées
    d.polygon([(250,560),(300,520),(330,640),(285,650)],fill=sec+(255,))
    d.polygon([(774,560),(724,520),(694,640),(739,650)],fill=sec+(255,))
    return lay
def kossou(sec):
    lay,d=L(); r=30
    for row in range(6):
        y=95+row*44
        for col in range(-1,30):
            x=col*52+(26 if row%2 else 0)
            if 300< x <724 and y<150: continue
            if 360<x<664: continue
            d.arc([x-r,y-r,x+r,y+r],0,180,fill=sec+(255,),width=11)
    return lay
def savanes(sec):
    lay,d=L()
    def br(x,y,ang,ln,w,depth):
        if depth==0 or w<6: return
        x2=x+ln*math.cos(math.radians(ang)); y2=y-ln*math.sin(math.radians(ang))
        d.line([(x,y),(x2,y2)],fill=sec+(255,),width=int(w)); d.ellipse([x2-w/2,y2-w/2,x2+w/2,y2+w/2],fill=sec+(255,))
        br(x2,y2,ang+28,ln*0.68,w*0.62,depth-1); br(x2,y2,ang-30,ln*0.7,w*0.62,depth-1)
    d.line([(512,900),(512,640)],fill=sec+(255,),width=58)
    br(512,650,90,150,48,4)
    return lay
def hautsass(sec):
    lay,d=L()
    # tête d'antilope angulaire (face) et deux cornes en zigzag vers les épaules
    d.polygon([(512,505),(458,400),(470,345),(512,330),(554,345),(566,400)],fill=sec+(255,))
    d.polygon([(470,345),(420,280),(360,210),(330,150),(372,165),(410,230),(470,300),(490,335)],fill=sec+(255,))
    d.polygon([(554,345),(604,280),(664,210),(694,150),(652,165),(614,230),(554,300),(534,335)],fill=sec+(255,))
    # oreilles
    d.polygon([(458,360),(380,350),(452,385)],fill=sec+(255,)); d.polygon([(566,360),(644,350),(572,385)],fill=sec+(255,))
    return lay
def dengue(sec,acc):
    lay,d=L()
    d.polygon([(280,690),(340,610),(450,600),(500,660),(480,760),(400,800),(280,790)],fill=sec+(255,))
    d.polygon([(300,560),(330,505),(420,495),(450,540),(410,580),(320,585)],fill=sec+(255,))
    d.polygon([(560,760),(600,690),(700,670),(748,720),(748,840),(640,860),(570,830)],fill=sec+(255,))
    d.line([(345,615),(445,606)],fill=acc+(255,),width=10); d.line([(605,695),(698,677)],fill=acc+(255,),width=10)
    return lay
def yamous(sec,acc):
    lay,d=L()
    body=[(280,640),(360,600),(560,592),(680,600),(745,620),(745,660),(680,676),(560,690),(360,688),(280,670)]
    d.polygon(body,fill=sec+(255,))
    for k in range(9):
        x=330+k*44
        d.polygon([(x,603),(x+18,575),(x+36,603)],fill=sec+(255,))
        d.polygon([(x+8,640),(x+18,625),(x+28,640)],fill=acc+(255,))
    d.ellipse([690,618,708,636],fill=acc+(255,))
    return lay
def woroba(sec):
    lay,d=L()
    arcband(d,420,640,150,170,95,265,52,sec+(255,))
    arcband(d,604,640,150,170,-85,85,52,sec+(255,))
    d.polygon([(470,480),(512,540),(554,480)],fill=sec+(255,))
    return lay
J=[('10_Lagunes_Dabou','#a90bfa',lambda: lagunes(hx('#3caea3'))),
   ('11_Kossou_Sporting','#00ff85',lambda: kossou(hx('#127a7a'))),
   ('12_Savanes_Poro','#ff7a00',lambda: savanes(hx('#1d1d1d'))),
   ('13_Haut-Sassandra_Marahoue','#00e5ff',lambda: hautsass(hx('#3f8a3a'))),
   ('14_Denguele_Kabadougou','#a6ff00',lambda: dengue(hx('#8a4a26'),hx('#f2c14e'))),
   ('15_Yamoussoukro_District','#ff2d95',lambda: yamous(hx('#1f6b3a'),hx('#f4f1e8'))),
   ('16_Woroba_Worodougou','#ffe600',lambda: woroba(hx('#1d1d1d')))]
only=sys.argv[3:] 
for n,b,f in J:
    if only and n[:2] not in only: continue
    base=hx(b); im=prepare(n,base); im=apply(im,base,f()); im.save(f'{W}/{n}_gardien_v2.png'); print(n)