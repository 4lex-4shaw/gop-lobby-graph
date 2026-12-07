import re
SUFFIX = set('INC INCORPORATED CORP CORPORATION CO COMPANY LLC L L C LP LLP LTD PLC THE PC PLLC NA'.split())
def _clean(s):
    s = s.upper().replace('&', ' AND ')
    s = re.sub(r"[’'`]", '', s)
    s = re.sub(r'[^A-Z0-9 ]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
def org_keys(name):
    if not name: return []
    n = name.upper()
    if 'ON BEHALF OF' in n: return []
    parts = [n]
    m = re.findall(r'\(([^)]*)\)', n)
    base = re.sub(r'\([^)]*\)', ' ', n)
    parts = [base]
    for x in re.split(r'\b(?:D/B/A|DBA|F/K/A|FKA|FORMERLY|AKA)\b', base):
        parts.append(x)
    for x in m:
        x2 = re.sub(r'^(?:FKA|F/K/A|FORMERLY|DBA|AKA)\s+', '', x.strip())
        parts.append(x2)
    keys = []
    for p in parts:
        p = re.sub(r'\bAND (?:ITS )?(?:AFFILIATES|SUBSIDIARIES|VARIOUS SUBSIDIARIES)\b.*$', '', p)
        p = re.sub(r'\b(?:AND|&) VARIOUS SUBSIDIARIES\b.*$', '', p)
        t = [w for w in _clean(p).split() if w not in SUFFIX]
        while t and t[-1] in ('AND', 'OF'): t.pop()
        k = ' '.join(t)
        if len(k) >= 3 and k not in keys: keys.append(k)
    return keys
PSUF = set('JR SR II III IV MR MRS MS DR HON'.split())
def person_key(name):
    if not name: return ''
    n = name.upper()
    if ',' in n:
        last, first = n.split(',', 1); n = first + ' ' + last
    t = [w for w in _clean(n).split() if w not in PSUF and len(w) > 1]
    if len(t) < 2: return ''
    return t[0] + ' ' + t[-1]
GENERIC = set('US USA U S GLOBAL GROUP HOLDINGS HOLDING SERVICES SERVICE AMERICA AMERICAS NORTH INTERNATIONAL WORLDWIDE ENTERPRISES THE'.split())
def core(k):
    t = [w for w in k.split() if w not in GENERIC]
    c = ' '.join(t)
    return c if (len(t) >= 2 or (len(t) == 1 and len(t[0]) >= 4)) else ''
