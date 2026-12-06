import sys,pickle,itertools,json
sys.path.insert(0,'.')
from metrique import D2
sil=pickle.load(open('sil.pkl','rb'))
clubs=['Montagnes','Bas-Sassandra','Comoé','Gôh-Djiboua','Lacs Nzi','Vallée du Bandama','Zanzan','Abidjan District','Riviera Stars','Lagunes Dabou','Kossou Sporting','Savanes Poro','Haut-Sassandra','Denguélé','Yamoussoukro','Woroba']
cache={}
def d(a,b,shirt=False):
    k=(a,b,shirt) if a<b else (b,a,shirt)
    if k not in cache:
        sa,sb=sil[a],sil[b]
        if shirt: sa,sb=sa[:-2],sb[:-2]
        cache[k]=D2(sa,sb)
    return cache[k]
EXC={('Zanzan','Abidjan District'):('ext','dom'),('Haut-Sassandra','Yamoussoukro'):('tr','dom'),('Yamoussoukro','Haut-Sassandra'):('dom','tr')}
rows=[]
for h,a in itertools.permutations(clubs,2):
    if (h,a) in EXC: kh,ka=EXC[(h,a)]; regle='exception'
    else:
        kh='dom'; ka='dom' if d((h,'dom'),(a,'dom'))>=22 else 'ext'; regle='normale'
    H,A=(h,kh),(a,ka); champ=d(H,A)
    gh,ga='gk','gk'
    def bad(g,own,opp): return d(g,opp,True)<15 or d(g,own,True)<15
    if bad((h,gh),H,A) and (h,'gkv') in sil: gh='gkv'
    if bad((a,ga),A,H) and (a,'gkv') in sil: ga='gkv'
    if d((h,gh),(a,ga),True)<10 and (a,'gkv') in sil: ga='gkv'
    GH,GA=(h,gh),(a,ga)
    v=dict(gh_adv=d(GH,A,True),gh_siens=d(GH,H,True),ga_adv=d(GA,H,True),ga_siens=d(GA,A,True),gg=d(GH,GA,True))
    rows.append(dict(domicile=h,exterieur=a,regle=regle,tenue_dom=kh,tenue_ext=ka,gardien_dom=gh,gardien_ext=ga,ecart_champ=round(champ,1),**{k:round(x,1) for k,x in v.items()}))
json.dump(rows,open('final_rows.json','w'),ensure_ascii=False,indent=0)
print('matchs:',len(rows))
print('champ < 22 :',[(r['domicile'],r['tenue_dom'],r['exterieur'],r['tenue_ext'],r['ecart_champ']) for r in rows if r['ecart_champ']<22])
var=[r for r in rows if 'gkv' in (r['gardien_dom'],r['gardien_ext'])]
print('matchs avec variante:',len(var))
worst=[]
for r in var:
    if r['gardien_dom']=='gkv': worst.append((min(r['gh_adv'],r['gh_siens'],r['gg']),r['domicile'],'à domicile contre',r['exterieur']))
    if r['gardien_ext']=='gkv': worst.append((min(r['ga_adv'],r['ga_siens'],r['gg']),r['exterieur'],'en déplacement à',r['domicile']))
worst.sort()
for w in worst: print('  variante %-18s %-18s %-18s écart min %.1f'%(w[1],w[2],w[3],w[0]))
gkmain=[(min(r['gh_adv'],r['gh_siens']) if r['gardien_dom']=='gk' else 99, min(r['ga_adv'],r['ga_siens']) if r['gardien_ext']=='gk' else 99, r['gg']) for r in rows]
print('gardiens principaux sous 15 :',sum(1 for a,b,g in gkmain if a<15 or b<15),' entre 15 et 22 :',sum(1 for a,b,g in gkmain if 15<=min(a,b)<22),' duels gardiens <10 :',sum(1 for *_,g in gkmain if g<10))
for k in [('Haut-Sassandra','tr'),('Yamoussoukro','dom')]:
    print('Haut-Sassandra 3e vs Yamoussoukro dom :',round(d(('Haut-Sassandra','tr'),('Yamoussoukro','dom')),1)); break