#!/usr/bin/env python3
"""Recompress every chunked gzip+base64 blob in a page with zopfli (same gzip format, same decompressed bytes, ~5% smaller).
usage: repack_blobs.py <src.tsx> <dst.tsx>   (run with zvenv/bin/python; asserts each blob round-trips byte-identically)"""
import sys,re,gzip,base64
import zopfli.gzip as zg
src,dst=sys.argv[1],sys.argv[2]
t=open(src).read()
CHUNK=80_000
joins=list(re.finditer(r'^const ([A-Z_]+Z) = ((?:[A-Z_]+Z\d+)(?: \+ [A-Z_]+Z\d+)*);$',t,re.M))
saved=0
for m in reversed(joins):
    name=m.group(1); parts=m.group(2).split(' + ')
    vals=[]; spans=[]
    for p in parts:
        mm=re.search(r'^const '+p+r' = "([A-Za-z0-9+/=]*)";\n',t,re.M); vals.append(mm.group(1)); spans.append(mm.span())
    b64=''.join(vals); raw=gzip.decompress(base64.b64decode(b64))
    nb=base64.b64encode(zg.compress(raw,numiterations=15)).decode()
    assert gzip.decompress(base64.b64decode(nb))==raw
    if len(nb)>=len(b64): continue
    chunks=[nb[i:i+CHUNK] for i in range(0,len(nb),CHUNK)]
    block='\n'.join(f'const {name}{i} = "{c}";' for i,c in enumerate(chunks))+'\n'
    # all chunk consts are contiguous lines; replace from first to last, then the join line
    a,b=spans[0][0],spans[-1][1]
    assert all(spans[i][1]==spans[i+1][0] for i in range(len(spans)-1)),name
    join=f"const {name} = {' + '.join(f'{name}{i}' for i in range(len(chunks)))};"
    js,je=m.span()
    assert je<=a or js>=b
    if js>=b: t=t[:js]+join+t[je:]; t=t[:a]+block+t[b:]
    else: t=t[:a]+block+t[b:]; t=t[:js]+join+t[je:]
    saved+=len(b64)-len(nb); print(name,len(b64),'->',len(nb))
open(dst,'w').write(t); print('saved',saved,'bytes; page',len(t.encode()))
