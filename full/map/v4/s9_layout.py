# Deterministic partisan layout: D bubble left, R bubble right, middle band for I / mixed / unknown / non-derivable.
import json, math, collections, numpy as np
V2='/workspace/mapbuild/v2/'; V3='/workspace/mapbuild/v3/'
d=json.load(open(V2+'map_v2.json')); x=json.load(open(V3+'map_v3_indexed.json')); TYS=d['TYS']
rows=[r.split('|') for r in d['rows']]; N=len(rows); ND=d['ndrawn']
src=open(V3+'v3.tsx').read()
import re
TY=re.findall(r'"([^"|]*)\|(\d)\|([^"]*)"', src.split('const TY: string[][] = ')[1].split('\n')[0])
def pe(t):
    a=t.split('.'); return (int(a[0],36),int(a[1],36),int(a[2],36),int(a[3],36))
E=[pe(t) for t in d['es'].split(' ') if t]+[pe(t) for t in x['ixe'].split(' ') if t]
M=lambda r: [int(v,36) for v in r[7].split('.')] if r[7] else []
mv=lambda m,j: m[j] if j<len(m) else 0
inc=collections.defaultdict(float)
for s,t,ty,v in E:
    if TY[ty][2]=='$': inc[s]+=v; inc[t]+=v
def money(i):
    r=rows[i]; k=r[0]; m=M(r)
    if k=='L': return mv(m,5)*1000+(mv(m,9)+mv(m,11)+mv(m,12)+mv(m,16)+mv(m,25))*100
    if k=='M': return (mv(m,1)+mv(m,2)+mv(m,3))*100+(mv(m,5)+mv(m,6))*1000+mv(m,12)*100
    if k=='K': return (mv(m,1)+mv(m,4))*1000
    if k=='S': return mv(m,0)*1000+mv(m,1)*100
    if k=='C': return mv(m,0)*100
    if k in 'NB': return max(mv(m,0)*1000,inc[i])
    return inc[i]
MON=[money(i) for i in range(N)]
# ---- lean ----
base={}
for i,r in enumerate(rows):
    if r[0] in 'LMSCW' and r[2] in ('R','D'): base[i]=1.0 if r[2]=='R' else -1.0
    elif r[0] in 'LM' and r[2] in ('I','M'): base[i]=0.0
lean=dict(base); how={i:'record' for i in base}
for i in range(N):
    if i in lean: continue
    R=Dm=0.0
    for s,t,ty,v in E:
        if s!=i and t!=i: continue
        o=t if s==i else s
        if o not in base or base[o]==0: continue
        w=math.log10(1+v) if TY[ty][2]=='$' else 1.0
        sg=-1 if TYS[ty]=='ieopp' else 1
        if base[o]*sg>0: R+=w
        else: Dm+=w
    if R+Dm>=2: lean[i]=(R-Dm)/(R+Dm); how[i]='ties'
    else: lean[i]=None; how[i]='none'
cls=['R' if (lean[i] is not None and lean[i]>=0.33) else 'D' if (lean[i] is not None and lean[i]<=-0.33) else 'X' for i in range(N)]
# same-party degree
deg=collections.Counter(); tdeg=collections.Counter()
for s,t,ty,v in E:
    tdeg[s]+=1; tdeg[t]+=1
    if cls[s]==cls[t] and cls[s] in 'RD': deg[s]+=1; deg[t]+=1
lm=math.log10(max(MON)+1)
rad=lambda i: 1.8+8.2*max(0.0,min(1.0,(math.log10(1+MON[i])-3)/(lm-3)))**1.3
GA=math.pi*(3-math.sqrt(5))
pos=np.zeros((N,2)); tgt=np.zeros((N,2)); R_=np.array([rad(i) for i in range(N)])
RB={}
CEN={'D':(240.0,350.0),'R':(760.0,350.0)}
for c in 'DR':
    mem=[i for i in range(N) if cls[i]==c]
    mem.sort(key=lambda i:(-deg[i],-MON[i],i))
    area=sum((R_[i]+1.2)**2 for i in mem)*math.pi
    Rb=min(200.0,math.sqrt(area/0.55/math.pi))
    cx,cy=CEN[c]; RB[c]=Rb
    for k,i in enumerate(mem):
        rr=Rb*math.sqrt((k+0.5)/len(mem)); a=k*GA
        p=(cx+rr*math.cos(a), cy+rr*1.4*math.sin(a))
        # weaker partisans drift toward the middle band
        p=(p[0]+(-1 if c=='R' else 1)*(1-abs(lean[i]))*35, p[1])
        tgt[i]=p
    print(c,len(mem),'bubble radius',round(Rb))
mid=[i for i in range(N) if cls[i]=='X']
mid.sort(key=lambda i:(lean[i] is None, -tdeg[i], -MON[i], i))
print('middle',len(mid),'derived',sum(1 for i in mid if lean[i] is not None))
for k,i in enumerate(mid):
    rr=math.sqrt(k+0.5); a=k*GA
    tgt[i]=(500+(lean[i] or 0)*45+ 55*rr/math.sqrt(len(mid))*math.cos(a), 350+300*rr/math.sqrt(len(mid))*math.sin(a))
pos=tgt.copy()
drawn=np.array([i<ND for i in range(N)])
for it in range(220):
    dx=pos[:,None,:]-pos[None,:,:]; dist=np.sqrt((dx**2).sum(-1))+1e-9
    need=(R_[:,None]+R_[None,:]+1.0)
    ov=np.clip(need-dist,0,None); np.fill_diagonal(ov,0)
    w=drawn[:,None]&drawn[None,:]
    ov=ov*w
    push=(dx/dist[...,None]*ov[...,None]).sum(1)*0.5
    pos=pos+push+(tgt-pos)*0.04
pos[:,0]=np.clip(pos[:,0],8,992); pos[:,1]=np.clip(pos[:,1],8,692)
ov=0
dx=pos[:,None,:]-pos[None,:,:]; dist=np.sqrt((dx**2).sum(-1)); need=(R_[:,None]+R_[None,:]); m=(dist<need*0.8)&drawn[:,None]&drawn[None,:]; np.fill_diagonal(m,False)
print('overlapping drawn pairs',int(m.sum()//2))
def b36(n):
    s='';n=int(round(n))
    if n<=0: return '0'
    while n: s="0123456789abcdefghijklmnopqrstuvwxyz"[n%36]+s; n//=36
    return s
lay=' '.join(f"{b36(pos[i,0]*2)}.{b36(pos[i,1]*2)}.{b36(MON[i]/100)}.{ {'R':'r','D':'d','X':'x'}[cls[i]] }{'' if lean[i] is None else b36((lean[i]+1)*50)}" for i in range(N))
BUB={c:[CEN[c][0],CEN[c][1],RB[c],RB[c]*1.4] for c in 'DR'}; BUB['X']=[500,350,55,300]
json.dump({'bub':BUB,'lay':lay,'cls':cls,'lean':[lean[i] for i in range(N)],'how':[how[i] for i in range(N)],'money':MON,'deg':[deg[i] for i in range(N)],'x':pos[:,0].tolist(),'y':pos[:,1].tolist()},open('/workspace/mapbuild/v4/map_v4_layout.json','w'))
print('lay bytes',len(lay))
print(collections.Counter((rows[i][0],cls[i]) for i in range(N)))
