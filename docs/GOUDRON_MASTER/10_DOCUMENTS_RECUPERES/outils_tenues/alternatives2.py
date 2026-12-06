import sys,pickle,itertools
sys.path.insert(0,'.')
from metrique import D2
from kits import hx
sil=pickle.load(open('sil.pkl','rb')); res,besoin=pickle.load(open('res.pkl','rb'))
R={(r['dom'],r['ext']):r for r in res}
pal={'argent':'#e8edf2','noir':'#1d1d1d','blanc':'#ffffff','anthracite':'#4a4f55','rouge fluo':'#ff1a1a','bleu ciel':'#4fc3ff','jaune fluo':'#ffe600',
'orange fluo':'#ff7a00','violet':'#a90bfa','lime':'#a6ff00','rose':'#ff2d95','cyan':'#00e5ff','bleu électrique':'#0060ff','menthe':'#00ff85','magenta':'#ff00e6','corail':'#ff3157','turquoise':'#00f0c8','marine':'#14365c'}
cands={}
for a,b in itertools.permutations(pal,2):
    for p in (.65,.5):
        cands[f'{a} / {b}'+(' (moitié-moitié)' if p==.5 else '')]=[(hx(pal[a]),p*.6),(hx(pal[b]),(1-p)*.6)]
def sh(k): return sil[k][:-2]
# matchs où chaque club change de gardien (côté, kits portés)
matchs={}
for c,lst in besoin.items():
    for opp,role,H,A in lst:
        h,a=H[0],A[0]; r=R[(h,a)]
        if role=='duel de gardiens' and c!=a: continue   # seul le visiteur change
        matchs.setdefault(c,set()).add((h,a,H[1],A[1]))
chosen={}
def score(c,s,fixed):
    worst=(99,None)
    for h,a,kh,ka in matchs[c]:
        mine=(h,kh) if c==h else (a,ka); theirs=(a,ka) if c==h else (h,kh); opp=a if c==h else h
        og=fixed.get(opp) if opp in matchs and any(m[:2]==(h,a) for m in matchs[opp]) else None
        ogs=og if og is not None else sh((opp,'gk'))
        for lab,t in (('ses joueurs',sh(mine)),('joueurs adverses',sh(theirs)),('gardien adverse',ogs)):
            v=D2(s,t)
            if v<worst[0]: worst=(v,f'{lab} ({opp})')
    for k in ('dom','ext'):
        v=D2(s,sh((c,k)))
        if v<worst[0]: worst=(v,f'sa propre tenue {k}')
    return worst
fixed={'Zanzan':[(hx('#e8edf2'),.65*.6),(hx('#1d1d1d'),.35*.6)]}
order=sorted(matchs,key=lambda c:-len(matchs[c]))
out={}
for c in order:
    if c=='Zanzan':
        out[c]=('argent / noir (décision DA)',)+score(c,fixed[c],fixed); continue
    best=max(((n,)+score(c,s,fixed) for n,s in cands.items()),key=lambda x:x[1])
    fixed[c]=cands[best[0]]; out[c]=best
for c in order:
    n,v,why=out[c]; m=sorted((h,a) for h,a,_,_ in matchs[c])
    print(f'{c:18s} {n:40s} écart minimal {v:5.1f}  (le plus proche : {why})  matchs : {m}')
pickle.dump((out,matchs),open('alt2.pkl','wb'))