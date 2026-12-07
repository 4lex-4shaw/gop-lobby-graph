#!/usr/bin/env python3
"""Nodes that have at least one dated money tie on the map (these are the entities the timeline can correlate).
usage: money_nodes.py <graph_out_dir> <page.tsx> > money_nodes.json"""
import sys,re,json
g,page=sys.argv[1],sys.argv[2]
src=open(page).read()
m=re.search(r'const TY: string\[\]\[\] = \[(.*?)\]\.map',src,re.S)
ty=re.findall(r'"([^"]*)"',m.group(1))
money=[t.split('|')[2:3]==['$'] for t in ty]
def edges(p):
    out=[]
    for tok in open(p).read().split():
        a=tok.split('.'); out.append((int(a[0],36),int(a[1],36),int(a[2],36)))
    return out
E=edges(f'{g}/es.txt')+edges(f'{g}/ixe.txt')
DV={}
for tok in open(f'{g}/dt.txt').read().split():
    m=re.match(r'([0-9a-z]+)([A-Z])(.*)$',tok)
    if m: DV[int(m.group(1),36)]=sum(int(x[2:],36) for x in m.group(3).split(',') if len(x)>2)
dated=set(DV)
tot={}
for i,(s,t,y) in enumerate(E):
    if y<len(money) and money[y] and i in dated:
        for n in (s,t): tot[n]=tot.get(n,0)+DV[i]
nodes=tot
print(json.dumps({str(k):v for k,v in sorted(tot.items())}))
print(len(E),len(dated),len(nodes),file=sys.stderr)
