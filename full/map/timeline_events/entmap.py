"""Map page rows (rows.txt + ids.json of a map build) to LDA client names / registrant ids."""
import re,json
SUF=re.compile(r'\b(INC|INCORPORATED|LLC|L L C|LLP|LP|CORP|CORPORATION|CO|COMPANY|THE|LTD|PLC|AND|PLLC|PC|PA|GROUP|HOLDINGS?|USA|US|AMERICA|NA|SA|AG|LIMITED)\b')
def loose(n):
    t=re.sub(r'\(.*?\)','',(n or '').upper()); t=re.sub(r'\b(ON BEHALF OF|OBO|FKA|F/K/A|DBA|D/B/A|AKA|FORMERLY)\b.*$','',t)
    t=re.sub(r'[^A-Z0-9& ]',' ',t).replace('&',' AND ')
    k=''.join(SUF.sub(' ',t).split())
    return k or ''.join(t.split())
def load_rows(rows_path,ids_path):
    rows=[r for r in open(rows_path).read().split('\n')]
    ids=json.load(open(ids_path))
    if rows and rows[-1]=='': rows=rows[:-1]
    assert len(rows)==len(ids),(len(rows),len(ids))
    out=[]
    for i,(r,d) in enumerate(zip(rows,ids)):
        a=r.split('|'); out.append({'i':i,'k':a[0],'name':a[1],'lean':a[2],'sub':a[3],'id':d})
    return out
