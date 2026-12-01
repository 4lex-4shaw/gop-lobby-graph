# v3: ties for indexed-only entities (drawn on the Page only while selected).
# Inputs: v2/map_v2.json, v2/map_v2_ids.json, v3/s5x.pkl (s5 re-run with every L/M/K node in scope).
# Keeps edges whose endpoints are both in the v2 row list and at least one endpoint is indexed-only;
# caps 6 per (indexed node, edge type); places each indexed node near its drawn neighbours.
import json, pickle, collections, math
V2='/workspace/mapbuild/v2/'; V3='/workspace/mapbuild/v3/'
d=json.load(open(V2+'map_v2.json')); ids=json.load(open(V2+'map_v2_ids.json'))['ids']
nd=d['ndrawn']; TYS=d['TYS']; idx={i:j for j,i in enumerate(ids)}
rows=d['rows']
XY={}
for j,r in enumerate(rows[:nd]):
    a=r.split('|'); XY[j]=(int(a[4],36),int(a[5],36))
old=set()
for t in d['es'].split(' '):
    a=t.split('.'); old.add((int(a[0],36),int(a[1],36),int(a[2],36)))
E=pickle.load(open(V3+'s5x.pkl','rb'))['E']
cand=[]
for s,t,ty,v,c in E:
    if s not in idx or t not in idx: continue
    a,b=idx[s],idx[t]
    if a<nd and b<nd: continue
    k=TYS.index(ty)
    if (a,b,k) in old: continue
    cand.append((a,b,k,v,c))
per=collections.defaultdict(list)
for e in cand:
    for n in (e[0],e[1]):
        if n>=nd: per[(n,e[2])].append(e)
keep=set()
for key,lst in per.items():
    for e in sorted(lst,key=lambda e:(e[4],-e[3]))[:6]: keep.add(e)
keep=sorted(keep,key=lambda e:(e[2],e[0],e[1]))
# positions: mean of drawn neighbours + deterministic offset
nb=collections.defaultdict(list)
for a,b,k,v,c in keep:
    if a>=nd and b<nd: nb[a].append(XY[b])
    if b>=nd and a<nd: nb[b].append(XY[a])
pos={}
for n,pts in nb.items():
    x=sum(p[0] for p in pts)/len(pts); y=sum(p[1] for p in pts)/len(pts)
    ang=(n*2.399963)%(2*math.pi); x+=18*math.cos(ang); y+=18*math.sin(ang)
    pos[n]=(max(5,min(995,round(x))),max(5,min(695,round(y))))
# indexed nodes with ties only to other indexed nodes: place at mean of their placed neighbours, else skip
for a,b,k,v,c in keep:
    for n,o in ((a,b),(b,a)):
        if n>=nd and n not in pos and o in pos: pos[n]=(pos[o][0]+12,pos[o][1]+12)
def b36(n):
    n=int(round(n)); s='0123456789abcdefghijklmnopqrstuvwxyz'; o=''
    while True:
        o=s[n%36]+o; n//=36
        if n==0: return o
keep=[e for e in keep if (e[0]<nd or e[0] in pos) and (e[1]<nd or e[1] in pos)]
toks=[f"{b36(a)}.{b36(b)}.{b36(k)}.{b36(v*4 if TYS[k]=='x' else v)}"+('' if c==0 else '.'+str(c)) for a,b,k,v,c in keep]
ptoks=[f"{b36(n)}.{b36(x)}.{b36(y)}" for n,(x,y) in sorted(pos.items())]
out={'ixp':' '.join(ptoks),'ixe':' '.join(toks)}
json.dump(out,open(V3+'map_v3_indexed.json','w'),separators=(',',':'))
kinds=collections.Counter(rows[n].split('|')[0] for n in pos)
print('indexed placed',len(pos),dict(kinds),'of',len(rows)-nd,'edges',len(toks),'bytes',len(out['ixe'])+len(out['ixp']))
print(collections.Counter(TYS[e[2]] for e in keep).most_common())
print('conf',collections.Counter(e[4] for e in keep))
