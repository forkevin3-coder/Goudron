import sys, colorsys
from PIL import Image, ImageFilter
S=sys.argv[1]; OUT=S+'/variantes_gardiens'
M=S+'/maillots_recus'; FIN=S+'/GOUDRON_maillots_District_10-16_copie_finale'
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
P={'argent':'#e8edf2','noir':'#1d1d1d','blanc':'#ffffff','marine':'#14365c','bleu ciel':'#4fc3ff','menthe':'#00ff85','orange fluo':'#ff7a00','magenta':'#ff00e6','lime':'#a6ff00','jaune fluo':'#ffe600','rouge fluo':'#ff1a1a','corail':'#ff3157'}
# club : (fichier de base, couleur principale, boîte écusson, c1, c2, nom de fichier)
J=[('Zanzan',M+'/d_zan_gk.png','#0060ff',(600,262,738,392),'argent','noir','06_Zanzan'),
('Abidjan District',M+'/d_abv_gk_v2.png','#ff3157',(595,270,735,400),'bleu ciel','marine','08_Abidjan_District'),
('Savanes Poro',FIN+'/12_Savanes_Poro_gardien.png','#ff7a00',(570,208,696,334),'menthe','marine','12_Savanes_Poro'),
('Denguélé',FIN+'/14_Denguele_Kabadougou_gardien.png','#a6ff00',(570,208,696,334),'orange fluo','noir','14_Denguele_Kabadougou'),
('Montagnes',M+'/d_mon_dom.png','#3b4a5e',(586,272,664,362),'magenta','argent','01_Montagnes_Tonkpi'),
('Yamoussoukro',FIN+'/15_Yamoussoukro_District_gardien.png','#ff2d95',(570,208,696,334),'lime','marine','15_Yamoussoukro_District'),
('Bas-Sassandra',M+'/d_bas_gk.png','#ff2d95',(625,265,722,365),'menthe','marine','02_Bas-Sassandra'),
('Haut-Sassandra',FIN+'/13_Haut-Sassandra_Marahoue_gardien.png','#00e5ff',(570,208,696,334),'jaune fluo','marine','13_Haut-Sassandra_Marahoue'),
('Comoé',M+'/d_com_gk.png','#00e5ff',(775,250,930,410),'jaune fluo','marine','03_Comoe_Indenie'),
('Lagunes Dabou',FIN+'/10_Lagunes_Dabou_gardien.png','#a90bfa',(570,208,696,334),'rouge fluo','marine','10_Lagunes_Dabou'),
('Gôh-Djiboua',M+'/d_goh_gk.png','#a90bfa',(805,235,960,385),'orange fluo','marine','04_Goh-Djiboua'),
('Kossou Sporting',FIN+'/11_Kossou_Sporting_gardien.png','#00ff85',(570,208,696,334),'corail','noir','11_Kossou_Sporting'),
('Vallée du Bandama',M+'/d_val_gk.png','#00ff85',(648,255,735,338),'magenta','blanc','05_Vallee_du_Bandama')]
def hsv(c): return colorsys.rgb_to_hsv(*[x/255 for x in c])
def scale(c,f): return tuple(max(0,min(255,round(x*f))) for x in c)
def run(sel=None):
    for club,src,main,box,c1,c2,name in J:
        if sel and club not in sel: continue
        im=Image.open(src).convert('RGBA')
        if im.size!=(1024,1024):
            k=1024/im.width; box=tuple(round(v*k) for v in box); im=im.resize((1024,1024),Image.LANCZOS)
        A=im.split()[3]
        edge=A.point(lambda v:255 if v>0 else 0).filter(ImageFilter.MinFilter(25))  # intérieur (contour exclu)
        px=im.load(); ep=edge.load()
        hm,sm,vm=hsv(hx(main)); C1,C2=hx(P[c1]),hx(P[c2])
        for y in range(1024):
            for x in range(1024):
                p=px[x,y]
                if p[3]==0: continue
                if box[0]<=x<=box[2] and box[1]<=y<=box[3]: continue
                h,s,v=hsv(p[:3]); dh=min(abs(h-hm),1-abs(h-hm))*360
                fam = (dh<22 and s>0.35*sm and abs(v-vm)<0.45) if sm>0.25 else (sum((a-b)**2 for a,b in zip(p[:3],hx(main)))**0.5<40)
                if fam:
                    f=v/vm if vm>0 else 1; px[x,y]=scale(C1,min(1.15,max(0.6,f)))+(p[3],)
                elif ep[x,y]:
                    px[x,y]=C2+(p[3],)
        if club=='Montagnes':   # effacer l'ancien logo « Z » (décision DA : aucun logo)
            for y in range(200,330):
                for x in range(250,380):
                    p=px[x,y]
                    if p[3]==255 and p[:3]==C2: px[x,y]=C1+(255,)
        im.save(f'{OUT}/{name}_gardien_variante.png'); print(name)
run(sys.argv[2:] or None)