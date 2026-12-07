"""Normalised firm keys for matching FEC employer strings to map firm nodes (kind R)."""
import json, re
from pathlib import Path
V10 = Path(__file__).resolve().parent.parent / "v10" / "out"
SUFX = {"LLP", "LLC", "INC", "PLLC", "PC", "CORP", "CORPORATION", "CO", "COMPANY", "LTD", "LP", "PLC", "THE", "L", "P", "C", "US", "USA", "PA", "CHTD", "CHARTERED", "INCORPORATED", "LIMITED"}
def norm(s):
    s = (s or "").upper().replace("&", " AND ")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^A-Z0-9 ]+", " ", s)
    t = s.split()
    while t and t[-1] in SUFX: t.pop()
    while t and t[0] == "THE": t.pop(0)
    return " ".join(t)
def load_firms():
    ids = json.loads((V10 / "ids.json").read_text())
    rows = (V10 / "rows.txt").read_text().splitlines()
    out = []
    for n, (i, r) in enumerate(zip(ids, rows)):
        if r.startswith("R|"):
            a = r.split("|")
            nm = a[1] if len(a) <= 8 else a[1] + " " + a[2]   # v10 has one row with a '|' inside the name
            out.append(dict(node=n, id=i, name=nm.replace("|", " "), key=norm(nm)))
    return out
