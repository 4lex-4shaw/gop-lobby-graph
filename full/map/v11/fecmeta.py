"""FEC committee/candidate master files 2010-2026 (bulk cm/cn/ccl on the box). Party a committee *files*:
CMTE_PTY_AFFILIATION, else its linked candidate's party (cm CAND_ID or ccl linkage). No name-based guesses."""
import zipfile, collections, pickle
from pathlib import Path
B = Path("/workspace/gop-lobby-graph/full/money_all/raw/fec_bulk")
CY = ["10", "12", "14", "16", "18", "20", "22", "24", "26"]
CACHE = Path(__file__).parent / "evidence" / "fecmeta.pkl"
def _lines(yy, kind):
    z = zipfile.ZipFile(B / f"{kind}{yy}.zip")
    nm = [n for n in z.namelist() if n.endswith(".txt")][0]
    for line in z.open(nm):
        yield line.decode("latin-1").rstrip("\n").split("|")
def P(x): return "R" if x in ("REP", "GOP") else "D" if x in ("DEM", "DFL") else ""
def load():
    if CACHE.exists(): return pickle.load(open(CACHE, "rb"))
    cand = collections.defaultdict(collections.Counter); cm = {}; cmp = collections.defaultdict(collections.Counter); link = collections.defaultdict(set); names = collections.defaultdict(set); conn = collections.defaultdict(set)
    for yy in CY:
        for q in _lines(yy, "cn"):
            p = P(q[2]);
            if p: cand[q[0]][p] += 1
        for q in _lines(yy, "cm"):
            cid = q[0]
            names[cid].add(q[1]); cm[cid] = dict(name=q[1], dsgn=q[8], tp=q[9], org=q[13] if len(q) > 13 else "", cand=q[14] if len(q) > 14 else "", cy=yy)
            p = P(q[10])
            if p: cmp[cid][p] += 1
            if len(q) > 14 and q[14]: link[cid].add(q[14])
            if len(q) > 13 and q[13].strip(): conn[q[13].strip()].add(cid)
        for q in _lines(yy, "ccl"):
            link[q[3]].add(q[0])
    candp = {c: v.most_common(1)[0][0] for c, v in cand.items() if len(v) == 1}
    party = {}; how = {}
    for cid in cm:
        if cid in cmp and len(cmp[cid]) == 1: party[cid] = next(iter(cmp[cid])); how[cid] = "fec_party_affiliation"; continue
        ps = {candp.get(c) for c in link.get(cid, ()) if candp.get(c)}
        if len(ps) == 1 and cm[cid]["tp"] in ("H", "S", "P") or len(ps) == 1 and cm[cid]["dsgn"] in ("D", "P", "A"):
            party[cid] = ps.pop(); how[cid] = "linked_candidate_party"
    out = dict(names={k: sorted(v) for k, v in names.items()}, cm=cm, party=party, how=how, candp=candp, conn={k: sorted(v) for k, v in conn.items()})
    pickle.dump(out, open(CACHE, "wb"))
    return out
if __name__ == "__main__":
    M = load(); print(len(M["cm"]), len(M["party"]), collections.Counter(M["how"].values()), len(M["candp"]))
    for c in ["C00401224", "C00694323", "C00504530", "C00003418", "C00495028"]: print(c, M["cm"].get(c, {}).get("name"), M["party"].get(c))
