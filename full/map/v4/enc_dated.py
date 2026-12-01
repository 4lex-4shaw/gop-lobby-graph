import json
d=json.load(open('/workspace/mapbuild/v4/map_v4_dated.json'))
A="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!#$%&()*+-;<"
assert len(A)>=72
def b36(n):
    s='';n=int(n)
    if n==0: return '0'
    while n: s="0123456789abcdefghijklmnopqrstuvwxyz"[n%36]+s; n//=36
    return s
cl=lambda m: max(0,min(71,int(m)))
parts=[]
for i,e in sorted(d['edges'].items(),key=lambda t:int(t[0])):
    if e['k']=='r': parts.append(b36(int(i))+'~'+A[cl(e['r'][0])]+A[cl(e['r'][1])])
    else:
        L={'q':3,'h':6,'y':12,'c':24}.get(e['k'],1)
        agg={}
        for m,v in e['m'].items(): g=cl(m)-cl(m)%L; agg[g]=agg.get(g,0)+v
        parts.append(b36(int(i))+e['k'].upper()+','.join(A[m]+b36(v) for m,v in sorted(agg.items())))
s=' '.join(parts)
open('/workspace/mapbuild/v4/dated_enc.txt','w').write(s)
print(len(s), len(parts))
