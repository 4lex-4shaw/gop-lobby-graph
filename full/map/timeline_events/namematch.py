"""Exact whole-phrase name matching of map entities in text (FR documents, Trump posts).
Rules: entity names are cleaned of corporate suffixes and parentheticals; government/generic names are not matched;
one-word names must be >=5 letters, appear Capitalized in the text, and must not be a common lowercase word in the corpus."""
import re,collections
CSUF=re.compile(r'^(INC|INCORPORATED|LLC|LLP|LP|CORP|CO|LTD|PLC|PLLC|PC|PA|N\.?A)$')
CORPW=re.compile(r'^(CORPORATION|COMPANY)$')
GOVW=re.compile(r'\b(COUNTY|CITY OF|STATE OF|TOWN OF|TOWNSHIP|PARISH|BOROUGH|VILLAGE OF|SCHOOL DISTRICT|PUBLIC SCHOOLS|TRIBE|NATION OF|BAND OF|PUEBLO)\b',re.I)
GOV=re.compile(r'^(CITY|COUNTY|STATE|TOWN|VILLAGE|PORT|DISTRICT|GOVERNMENT|COMMONWEALTH|REPUBLIC|EMBASSY|MINISTRY|OFFICE|DEPARTMENT|BOARD|UNIVERSITY OF|PEOPLE|AMERICAN$|NATIONAL$)\b|\bOF (AMERICA|THE UNITED STATES)$',re.I)
GENERIC={'AMERICA','AMERICAN','UNITED STATES','NATIONAL','INTERNATIONAL','GLOBAL','ENERGY','HEALTH','PARTNERS','STRATEGIES','CAPITAL','CONSULTING','SOLUTIONS','HOLDINGS','GROUP','FOUNDATION','INSTITUTE','COALITION','ALLIANCE','COUNCIL','ASSOCIATION','FUND','TRUST','PAC','AMERICANS','FREEDOM','LIBERTY','PATRIOT','PATRIOTS','VICTORY','REPUBLICAN','DEMOCRATIC','DEMOCRATS','REPUBLICANS','CONSERVATIVE','AMERICA FIRST','MAKE AMERICA GREAT AGAIN','MAGA','TRUMP','DONALD J TRUMP','DONALD TRUMP','WHITE HOUSE','CONGRESS','SENATE','HOUSE','FLORIDA','TEXAS','CALIFORNIA','NEW YORK','CHINA','JAPAN','MEXICO','CANADA','ISRAEL','BORDER','SECURITY','JUSTICE','PEACE','FAMILY','FAMILIES','JOBS','WORKERS','TAXPAYERS','SENIORS','VETERANS','FARMERS','PROSPERITY','GROWTH','FUTURE','PROGRESS','OPPORTUNITY'}
def clean(name,keep_corp=False):
    t=name or ''
    m=re.search(r'\b(on behalf of|obo|o/b/o)\b(.*)$',t,flags=re.I)
    if m and len(m.group(2).strip())>3: t=m.group(2)
    t=re.sub(r'\(.*?\)','',t); t=re.sub(r'\b(fka|f/k/a|formerly|dba|d/b/a|aka|via)\b.*$','',t,flags=re.I)
    t=re.sub(r'[^A-Za-z0-9&\'\- ]',' ',t)
    w=[x for x in t.split() if not CSUF.match(x.upper().rstrip('.'))]
    if not keep_corp:
        while w and CORPW.match(w[-1].upper()): w=w[:-1]
    while w and w[-1].upper() in ('THE','OF','AND','&'): w=w[:-1]
    while w and w[0].upper() in ('THE',): w=w[1:]
    return ' '.join(w)
def toks(s): return re.findall(r"[A-Za-z0-9&']+",s)
class Matcher:
    def __init__(self,ents,lower_common,person_tokens=frozenset(),lower_phr=None):
        """ents: list of (node_index,name,kind). lower_common: set of lowercase words common in the corpus."""
        self.idx=collections.defaultdict(list); self.info={}
        for i,nm,k in ents:
            c=clean(nm)
            if not c or GOV.search(c.upper()) or GOVW.search(c) or c.upper() in GENERIC: continue
            tk=toks(c)
            if not tk: continue
            if all(x.lower() in lower_common or x.upper() in GENERIC or len(x)<3 for x in tk) and len(tk)<=4:
                c2=clean(nm,keep_corp=True)
                if c2==c: continue
                c=c2; tk=toks(c)
            if lower_phr is not None and len(tk)>1 and ' '.join(tk).lower() in lower_phr: continue
            if len(tk)==1:
                w=tk[0]
                if len(w)<5 or w.lower() in lower_common or w.upper() in person_tokens or not w[0].isupper() and not w.isupper(): continue
                key=(w.upper(),); cs=True
            else:
                if len(c)<8: continue
                key=tuple(x.upper() for x in tk); cs=False
            self.idx[key[0]].append((key,i,cs,tk))
        self.maxn=max((len(v[0]) for L in self.idx.values() for v in L),default=1)
    def find(self,text):
        T=toks(text or ''); U=[t.upper() for t in T]; hits=set()
        for p,u in enumerate(U):
            for key,i,cs,tk in self.idx.get(u,()):
                n=len(key)
                if tuple(U[p:p+n])!=key: continue
                if cs:
                    w=T[p]
                    if not (w[0].isupper()): continue
                    if w.isupper() and len(w)<6 and not tk[0].isupper(): continue
                hits.add(i)
        return hits
