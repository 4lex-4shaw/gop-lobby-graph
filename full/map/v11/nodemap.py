"""Map v10 firm nodes (kind R) to LDA registrant ids. ids: 'R<n>' where n is an LDA registrant id when the
row's type is 'Lobbying firm', else a FARA registration number (fara_registrants.csv lda_registrant_ids)."""
import csv, json
from firmkeys import load_firms
FARA = {r["registration_number"]: r for r in csv.DictReader(open("/workspace/gop-lobby-graph/full/fara/fara_registrants.csv"))}
def firm_rids():
    rows = open("/workspace/gop-lobby-graph/full/map/v10/out/rows.txt").read().splitlines()
    out = {}
    for f in load_firms():
        n = f["id"][1:]; sub = rows[f["node"]].split("|")[3]
        if sub == "Lobbying firm": out[f["node"]] = {n}
        else: out[f["node"]] = {x.strip() for x in (FARA.get(n, {}).get("lda_registrant_ids") or "").split("|") if x.strip()}
    return out
