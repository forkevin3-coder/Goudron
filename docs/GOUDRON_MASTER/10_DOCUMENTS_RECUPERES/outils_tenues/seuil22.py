import sys,pickle,json,itertools
sys.path.insert(0,'.')
from metrique import D2
sil=pickle.load(open('sil.pkl','rb')); rows=json.load(open('final_rows.json'))
cache={}
def d(a,b):
    k=(a,b) if a<b else (b,a)
    if k not in cache: cache[k]=D2(sil[a][:-2],sil[b][:-2])
    return cache[k]
def evalm(h,a,kh,ka,gh,ga):
    H,A,GH,GA=(h,kh),(a,ka),(h,gh),(a,ga)
    return {'gh_adv':d(GH,A),'gh_siens':d(GH,H),'ga_adv':d(GA,H),'ga_siens':d(GA,A),'gg':d(GH,GA)}
out=[];chg=0
for r in rows:
    h,a,kh,ka=r['domicile'],r['exterieur'],r['tenue_dom'],r['tenue_ext']
    opts=[]
    for gh in (['gk','gkv'] if (h,'gkv') in sil else ['gk']):
        for ga in (['gk','gkv'] if (a,'gkv') in sil else ['gk']):
            v=evalm(h,a,kh,ka,gh,ga); opts.append((min(v.values()),-(gh=='gkv')-(ga=='gkv'),gh,ga,v))
    cur=evalm(h,a,kh,ka,r['gardien_dom'],r['gardien_ext']); curmin=min(cur.values())
    best=max(opts,key=lambda o:(o[0]>=22, o[1], o[0]) if False else (min(o[0],22), o[1], o[0]))
    # préférer le moins de variantes possible tant que le seuil est atteint ; sinon la meilleure valeur
    ok=[o for o in opts if o[0]>=22]
    best=max(ok,key=lambda o:(o[1],o[0])) if ok else max(opts,key=lambda o:o[0])
    if best[0]<curmin: best=(curmin,0,r['gardien_dom'],r['gardien_ext'],cur)
    if (best[2],best[3])!=(r['gardien_dom'],r['gardien_ext']): chg+=1
    out.append(dict(r,gardien_dom=best[2],gardien_ext=best[3],**{k:round(x,1) for k,x in best[4].items()},min_gardiens=round(best[0],1),avant=round(curmin,1)))
json.dump(out,open('final_rows_22.json','w'),ensure_ascii=False,indent=0)
before=sum(1 for r in out if r['avant']<22); after=[r for r in out if r['min_gardiens']<22]
print('matchs avec un gardien sous 22 — avant :',before,' après :',len(after),' sélections de gardien modifiées :',chg)
print('variantes utilisées (matchs):',sum(1 for r in out if 'gkv' in (r['gardien_dom'],r['gardien_ext'])))
lab={'gh_adv':'gardien dom / joueurs ext','gh_siens':'gardien dom / ses joueurs','ga_adv':'gardien ext / joueurs dom','ga_siens':'gardien ext / ses joueurs','gg':'gardien / gardien'}
from collections import Counter
cnt=Counter()
for r in sorted(after,key=lambda r:r['min_gardiens']):
    k=min(lab,key=lambda k:r[k]); cnt[k]+=1
    print(f"{r['domicile']:18s} ({r['tenue_dom']}) – {r['exterieur']:18s} ({r['tenue_ext']}) gardiens {r['gardien_dom']}/{r['gardien_ext']} : {r['min_gardiens']:5.1f}  [{lab[k]}]")
print(cnt)