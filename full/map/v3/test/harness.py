import json,sys
d=json.load(open('/workspace/mapbuild/v2/map_v2.json')); x=json.load(open('/workspace/mapbuild/v3/map_v3_indexed.json'))
rows=[r.split('|') for r in d['rows']]
es=d['es'] if isinstance(d['es'],list) else d['es'].split(' ')
def pe(t):
    a=t.split('.'); return (int(a[0],36),int(a[1],36),int(a[2],36),int(a[3],36),int(a[4]) if len(a)>4 and a[4] else 0)
ALLE=[pe(t) for t in es if t]+[pe(t) for t in x['ixe'].split(' ') if t]
src=open('/workspace/mapbuild/v3/v3.tsx').read()
import re
TY=re.findall(r'"([^"|]*)\|(\d)\|([^"]*)"', src.split('const TY: string[][] = ')[1].split('\n')[0])
def run(sels,cl=0):
    S=set(sels)
    st=[e for e in ALLE if (e[0] in S or e[1] in S) and e[4]<=cl]
    st=list(dict.fromkeys(st))
    owner={}
    for e in st:
        for a,b in ((e[0],e[1]),(e[1],e[0])):
            if a in S and b not in S: owner.setdefault(b,set()).add(sels.index(a))
    shared=[b for b,o in owner.items() if len(o)>1]
    money=sum(e[3] for e in st if TY[e[2]][2]=='$')
    per=[(rows[s][1][:40], sum(1 for e in st if s in e[:2]), sum(e[3] for e in st if s in e[:2] and TY[e[2]][2]=='$')) for s in sels]
    return len(st),len(owner),len(shared),money,per,[rows[b][1] for b in shared][:10]
if __name__=='__main__':
    q=sys.argv[1].lower(); cl=int(sys.argv[2]) if len(sys.argv)>2 else 0
    m=[i for i,r in enumerate(rows) if q in r[1].lower()][:40]
    print(len(m),[rows[i][1][:30] for i in m])
    print(run(m,cl))
