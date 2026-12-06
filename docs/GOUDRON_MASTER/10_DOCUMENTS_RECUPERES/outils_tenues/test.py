import sys, pickle, itertools, json
sys.path.insert(0,'.')
from metrique import D2
from kits import hx
sil=pickle.load(open('sil.pkl','rb'))
clubs=['Montagnes','Bas-Sassandra','Comoé','Gôh-Djiboua','Lacs Nzi','Vallée du Bandama','Zanzan','Abidjan District','Riviera Stars','Lagunes Dabou','Kossou Sporting','Savanes Poro','Haut-Sassandra','Denguélé','Yamoussoukro','Woroba']
ROUGE,ORANGE=15,22
pitch=[(hx('#2f6a3a'),.5),(hx('#275c32'),.5)]
cache={}
def d(a,b):
    k=(a,b) if a<b else (b,a)
    if k not in cache: cache[k]=D2(sil[a],sil[b])
    return cache[k]
res=[]; besoin={}
def niveau(v): return 'rouge' if v<ROUGE else 'orange' if v<ORANGE else 'vert'
for h,a in itertools.permutations(clubs,2):
    H=(h,'dom'); A=(a,'dom') if d((h,'dom'),(a,'dom'))>=ORANGE else (a,'ext')
    champ=d(H,A)
    if champ<ORANGE and d((h,'dom'),(a,'ext'))<d((h,'dom'),(a,'dom')): pass
    if champ<ROUGE:  # dernier recours : domicile change
        alt=max([((h,'ext'),(a,'dom')),((h,'ext'),(a,'ext'))],key=lambda p:d(*p))
        if d(*alt)>champ: H,A=alt; champ=d(H,A)
    gh,ga=(h,'gk'),(a,'gk')
    g={'gk_dom_vs_adv':d(gh,A),'gk_dom_vs_siens':d(gh,H),'gk_ext_vs_adv':d(ga,H),'gk_ext_vs_siens':d(ga,A),'gk_vs_gk':d(gh,ga)}
    if g['gk_dom_vs_adv']<ROUGE or g['gk_dom_vs_siens']<ROUGE: besoin.setdefault(h,[]).append((a,'domicile',H,A))
    if g['gk_ext_vs_adv']<ROUGE or g['gk_ext_vs_siens']<ROUGE: besoin.setdefault(a,[]).append((h,'extérieur',H,A))
    if g['gk_vs_gk']<10: besoin.setdefault(a,[]).append((h,'duel de gardiens',H,A))
    res.append(dict(dom=h,ext=a,tenue_dom=H[1],tenue_ext=A[1],champ=round(champ,1),**{k:round(v,1) for k,v in g.items()},
        pelouse_dom=round(D2(sil[H],pitch),1),pelouse_ext=round(D2(sil[A],pitch),1)))
pickle.dump((res,besoin),open('res.pkl','wb'))
print('matchs testés (aller + retour):',len(res))
print('champ rouge:',sum(r['champ']<ROUGE for r in res),' orange:',sum(ROUGE<=r['champ']<ORANGE for r in res))
print('extérieur porté:',sum(r['tenue_ext']=='ext' for r in res),' domicile obligé de changer:',sum(r['tenue_dom']=='ext' for r in res))
for c in clubs:
    if c in besoin: print(' gardien de',c,'remplacement nécessaire:',sorted(set((o,s) for o,s,_,_ in besoin[c])))
print('pelouse (D00 < 12):',sorted(set((r['dom'],r['tenue_dom'],r['pelouse_dom']) for r in res if r['pelouse_dom']<12)|set((r['ext'],r['tenue_ext'],r['pelouse_ext']) for r in res if r['pelouse_ext']<12)))
for k in ('dom','ext','gk'):
    print(k,'pelouse:',sorted(((c,round(D2(sil[(c,k)],pitch),1)) for c in clubs),key=lambda x:x[1])[:5])