import os
from PIL import Image
from collections import Counter
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M=S+'/maillots_recus'; N=M+'/lot_10-16_ecusson_corrige'; V=S+'/maillots_travail_v2'
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
# (fichier maillot, short, chaussettes) ; codes nominaux DA ; si codes short non fournis : couleur du maillot (hypothèse)
K={
'Montagnes':{'dom':(M+'/d_mon_dom.png','#3b4a5e','#3b4a5e'),'ext':(M+'/d_mon_ext.png','#f2c14e','#f2c14e'),'gk':(None,'#a6ff00','#a6ff00',[('#a6ff00',.85),('#1d1d1d',.15)])},
'Bas-Sassandra':{'dom':(M+'/d_bas_dom.png','#0f6fa8','#0f6fa8'),'ext':(M+'/d_bas_ext.png','#f2c14e','#f2c14e'),'gk':(M+'/d_bas_gk.png','#ff2d95','#ff2d95')},
'Comoé':{'dom':(M+'/d_com_dom.png','#5b2a86','#5b2a86'),'ext':(M+'/d_com_ext.png','#f4f1e8','#f4f1e8'),'gk':(M+'/d_com_gk.png','#00e5ff','#00e5ff')},
'Gôh-Djiboua':{'dom':(M+'/d_goh_dom.png','#6e1423','#6e1423'),'ext':(M+'/d_goh_ext.png','#f4f1e8','#f4f1e8'),'gk':(None,'#a90bfa','#a90bfa',[('#a90bfa',.85),('#1d1d1d',.12),('#f4f1e8',.03)])},
'Lacs Nzi':{'dom':(M+'/d_lac_dom.png','#1e3fa0','#1e3fa0'),'ext':(M+'/d_lac_ext.png','#ffffff','#ffffff'),'gk':(M+'/d_lac_gk.png','#ff00e6','#ff00e6')},
'Vallée du Bandama':{'dom':(M+'/d_val_dom.png','#f2a41c','#f2a41c'),'ext':(M+'/d_val_ext.png','#14365c','#14365c'),'gk':(None,'#00ff85','#00ff85',[('#00ff85',.85),('#14365c',.15)])},
'Zanzan':{'dom':(M+'/d_zan_dom.png','#e2b15a','#e2b15a'),'ext':(M+'/d_zan_ext.png','#8a1c3c','#8a1c3c'),'gk':(None,'#0060ff','#0060ff',[('#0060ff',.85),('#0d2a6b',.15)])},
'Abidjan District':{'dom':(M+'/d_abv_dom.png','#e2702f','#e2702f'),'ext':(M+'/d_abv_ext.png','#f4f1e8','#f4f1e8'),'gk':(M+'/d_abv_gk_v2.png','#1d1d1d','#1d1d1d')},
'Riviera Stars':{'dom':(M+'/d_abp_v3_dom.png','#14365c','#14365c'),'ext':(M+'/d_abp_v3_ext.png','#14365c','#f4f1e8'),'gk':(M+'/d_abp_v3_gk.png','#14365c','#00f0c8')},
'Lagunes Dabou':{'dom':(N+'/10_Lagunes_Dabou_domicile.png','#3caea3','#3caea3'),'ext':(N+'/10_Lagunes_Dabou_exterieur.png','#0d2a4a','#f4f1e8'),'gk':(V+'/10_Lagunes_Dabou_gardien_v2.png','#3caea3','#3caea3')},
'Kossou Sporting':{'dom':(N+'/11_Kossou_Sporting_domicile.png','#127a7a','#127a7a'),'ext':(N+'/11_Kossou_Sporting_exterieur.png','#f2c14e','#f4f1e8'),'gk':(V+'/11_Kossou_Sporting_gardien_v2.png','#127a7a','#127a7a')},
'Savanes Poro':{'dom':(N+'/12_Savanes_Poro_domicile.png','#1d1d1d','#1d1d1d'),'ext':(N+'/12_Savanes_Poro_exterieur.png','#f2c94c','#f4f1e8'),'gk':(V+'/12_Savanes_Poro_gardien_v2.png','#1d1d1d','#1d1d1d')},
'Haut-Sassandra':{'dom':(N+'/13_Haut-Sassandra_Marahoue_domicile.png','#3f8a3a','#3f8a3a'),'ext':(N+'/13_Haut-Sassandra_Marahoue_exterieur.png','#1d1d1d','#f4f1e8'),'gk':(V+'/13_Haut-Sassandra_Marahoue_gardien_v2.png','#3f8a3a','#3f8a3a')},
'Denguélé':{'dom':(N+'/14_Denguele_Kabadougou_domicile.png','#8a4a26','#8a4a26'),'ext':(N+'/14_Denguele_Kabadougou_exterieur.png','#f2c14e','#f4f1e8'),'gk':(V+'/14_Denguele_Kabadougou_gardien_v2.png','#8a4a26','#8a4a26')},
'Yamoussoukro':{'dom':(V+'/15_Yamoussoukro_District_domicile_v2.png','#1f6b3a','#1f6b3a'),'ext':(N+'/15_Yamoussoukro_District_exterieur.png','#1d1d1d','#f4f1e8'),'gk':(V+'/15_Yamoussoukro_District_gardien_v2.png','#1f6b3a','#1f6b3a')},
'Woroba':{'dom':(N+'/16_Woroba_Worodougou_domicile.png','#c62828','#c62828'),'ext':(N+'/16_Woroba_Worodougou_exterieur.png','#1d1d1d','#f4f1e8'),'gk':(V+'/16_Woroba_Worodougou_gardien_v2.png','#1d1d1d','#1d1d1d')},
}
def shirt_colours(path):
    im=Image.open(path).convert('RGBA'); im=im.resize((256,256))
    px=[p[:3] for p in im.getdata() if p[3]>250]
    c=Counter((r//24*24+12,g//24*24+12,b//24*24+12) for r,g,b in px)
    tot=len(px); out=[]
    for col,n in c.most_common(6):
        if n/tot<0.08: break
        # couleur moyenne réelle du groupe
        grp=[p for p in px if (p[0]//24*24+12,p[1]//24*24+12,p[2]//24*24+12)==col]
        out.append((tuple(sum(q[i] for q in grp)//len(grp) for i in range(3)),n/tot))
    s=sum(w for _,w in out); return [(c,w/s) for c,w in out]
def silhouette(spec):
    if len(spec)==4: sc=[(hx(c),w) for c,w in spec[3]]
    else: sc=shirt_colours(spec[0])
    return [(c,w*0.6) for c,w in sc]+[(hx(spec[1]),0.25),(hx(spec[2]),0.15)]