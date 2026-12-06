import sys,pickle
sys.path.insert(0,'.')
from metrique import D2
from kits import hx
sil=pickle.load(open('sil.pkl','rb')); res,besoin=pickle.load(open('res.pkl','rb'))
C={'argent / noir':('#e8edf2','#1d1d1d'),'noir / argent':('#1d1d1d','#e8edf2'),'blanc / noir':('#ffffff','#1d1d1d'),'anthracite / blanc':('#4a4f55','#ffffff'),
'rouge fluo / noir':('#ff1a1a','#1d1d1d'),'bleu ciel / noir':('#4fc3ff','#1d1d1d'),'jaune fluo / noir':('#ffe600','#1d1d1d'),'orange fluo / noir':('#ff7a00','#1d1d1d'),
'violet / blanc':('#a90bfa','#ffffff'),'lime / noir':('#a6ff00','#1d1d1d'),'rose / noir':('#ff2d95','#1d1d1d'),'cyan / noir':('#00e5ff','#1d1d1d'),'bleu électrique / blanc':('#0060ff','#ffffff')}
def shirt(c1,c2): return [(hx(c1),.65*.6),(hx(c2),.35*.6)]
def sh(k): return sil[k][:-2]
out={}
for club,lst in besoin.items():
    best=None
    for nom,(c1,c2) in C.items():
        s=shirt(c1,c2); worst=99; pire=None
        for opp,role,H,A in lst:
            mine=H if H[0]==club else A; theirs=A if H[0]==club else H
            for k,lab in ((mine,'ses joueurs'),(theirs,'adversaires'),((opp,'gk'),'gardien adverse')):
                v=D2(s,sh(k)) if k[1]!='gk' else D2(s,sh(k))
                if v<worst: worst,pire=v,(opp,lab)
        for k in ((club,'dom'),(club,'ext')):
            v=D2(s,sh(k)); 
            if v<worst: worst,pire=v,(club,'propre tenue '+k[1])
        if best is None or worst>best[1]: best=(nom,worst,pire)
    out[club]=best
    print(f'{club:18s} -> {best[0]:24s} écart minimal {best[1]:.1f} (le plus proche : {best[2]})')
pickle.dump(out,open('alt.pkl','wb'))