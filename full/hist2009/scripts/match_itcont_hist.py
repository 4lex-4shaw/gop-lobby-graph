#!/usr/bin/env python3
"""Match streamed itcont 2010-2022 rows to map lobbyists with the same
confidence rules as fec_match_all.py (employer / occupation / DC-area).
Emit typ-0 (member) and typ-3/23 (PAC) edge CSVs. Ambiguous same-name
ties are written aside, not applied."""
from __future__ import annotations

import collections
import csv
import datetime
import gzip
import json
import re
import sys
from pathlib import Path

REPO = Path("/workspace/gop-lobby-graph")
OUT = REPO / "full/hist2009/indiv_stream"
sys.path.insert(0, str(REPO / "full"))
from nicks import NICK  # noqa: E402

NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
SUF = {"JR", "SR", "II", "III", "IV"}
STOPW = {
    "THE", "LLC", "LLP", "INC", "GROUP", "GOVERNMENT", "RELATIONS", "STRATEGIES",
    "PARTNERS", "AFFAIRS", "PUBLIC", "CONSULTING", "ASSOCIATES", "AND", "COMPANY",
    "LAW", "CAPITOL", "POLICY", "ADVISORS", "STRATEGY", "STRATEGIC", "SOLUTIONS",
    "FIRM", "OF", "PLLC", "LTD", "CORP", "CORPORATION", "CO", "FOR", "USA", "US",
}
W = lambda s: re.findall(r"[A-Z0-9']{3,}", (s or "").upper())
LOBW = re.compile(
    r"LOBBY|GOVERNMENT RELATIONS|GOV(ERNMENT|'T)? AFFAIRS|PUBLIC (AFFAIRS|POLICY)|ADVOCA|LEGISLATIVE|POLICY",
    re.I,
)
PROW = re.compile(
    r"CONSULT|ATTORNEY|LAWYER|COUNSEL|PARTNER|PRINCIPAL|PRESIDENT|CEO|OWNER|EXECUTIVE|DIRECTOR|FOUNDER|MANAGING|VICE",
    re.I,
)
RANK = {
    "high_employer_matches_registrant": 0,
    "medium_lobbying_occupation": 1,
    "low_dc_area_professional": 2,
}


def cl(s: str) -> str:
    return " ".join(x for x in re.split(r"[\s\.]+", (s or "").upper().strip()) if x and x not in SUF)


def first_last_from_display(name: str) -> tuple[str, str]:
    raw = (name or "").strip()
    if "," in raw:
        la, rest = raw.split(",", 1)
        fi = rest.strip().split()[0] if rest.strip() else ""
        return fi, la
    parts = raw.split()
    if not parts:
        return "", ""
    if len(parts) == 1:
        return parts[0], ""
    return parts[0], parts[-1]


def normorg(s: str) -> str:
    return " ".join(w for w in W(s) if w not in STOPW)


def iso_date(dt: str) -> str:
    if len(dt) == 8 and dt.isdigit():
        # MMDDYYYY in itcont
        return f"{dt[4:8]}-{dt[0:2]}-{dt[2:4]}"
    return dt


def load_people() -> tuple[dict, set[str]]:
    P = {r["person_id"]: r for r in csv.DictReader(open(REPO / "full/money_all/people_all.csv"))}
    ids = json.loads((REPO / "full/map/v7/ids.json").read_text())
    rows = (REPO / "full/map/v7/rows.txt").read_text().splitlines()
    map_L: set[str] = set()
    for ident, row in zip(ids, rows):
        if row.startswith("L|") and ident.startswith("L"):
            pid = ident[1:]
            map_L.add(pid)
            if pid not in P:
                a = row.split("|")
                P[pid] = {
                    "person_id": pid,
                    "person_key": pid,
                    "name": a[1],
                    "merged_names": "",
                    "main_registrant": a[3] if len(a) > 3 else "",
                    "registrants": a[3] if len(a) > 3 else "",
                }
    return P, map_L


def build_index(P: dict):
    names: dict[str, set] = collections.defaultdict(set)
    regs: dict[str, set] = collections.defaultdict(set)
    for pid, r in P.items():
        fi, la = first_last_from_display(r.get("name") or "")
        if fi and la:
            names[pid].add((cl(la), fi.upper().split()[0].strip(".")))
        for alt in (r.get("merged_names") or "").split("|"):
            fi, la = first_last_from_display(alt)
            if fi and la:
                names[pid].add((cl(la), fi.upper().split()[0].strip(".")))
        main = r.get("main_registrant") or ""
        if main:
            regs[pid].add(main)
        for rg in (r.get("registrants") or "").split("|"):
            if rg.strip():
                regs[pid].add(rg.strip())
    allregs = {r for s in regs.values() for r in s}
    df = collections.Counter(w for r in allregs for w in set(W(r)))
    DIST = lambda w: w not in STOPW and df[w] <= 25
    regnorm = {normorg(r): r for r in allregs if normorg(r)}
    idx: dict[tuple[str, str], list] = collections.defaultdict(list)
    for pid, ns in names.items():
        rw: set[str] = set()
        phr: set[str] = set()
        for rg in regs[pid]:
            ws = W(rg)
            rw |= {w for w in ws if DIST(w)}
            t = re.findall(r"[A-Z0-9']+", rg.upper())[:2]
            if len(t) == 2 and any(DIST(x) for x in t):
                phr.add(" ".join(t))
        lasts = {l for l, _ in ns}
        rw -= {w for l in lasts for w in l.split()}
        for la, fi in ns:
            variants = {fi} | set(NICK.get(fi, [])) | {k for k, vs in NICK.items() if fi in vs}
            for f in variants:
                idx[(la, f)].append((pid, rw, phr, {normorg(r) for r in regs[pid]}))
    for k in idx:
        idx[k] = list({c[0]: c for c in idx[k]}.values())
    return idx, regnorm


def match_cycles(cycles: list[str]) -> None:
    P, map_L = load_people()
    idx, regnorm = build_index(P)
    print(f"people {len(P)} map_L {len(map_L)} name-keys {len(idx)}", flush=True)
    out, amb = [], []
    stat, rej = collections.Counter(), collections.Counter()
    seen: set[str] = set()
    for cyc in cycles:
        path = OUT / f"itcont_lobbyist_{cyc}.jsonl.gz"
        if not path.exists():
            print(f"missing {path}", flush=True)
            continue
        n = 0
        with gzip.open(path, "rt") as f:
            for line in f:
                if not line.strip():
                    continue
                d = json.loads(line)
                n += 1
                sub = d.get("sub_id") or ""
                if sub and sub in seen:
                    stat["dup_sub"] += 1
                    continue
                if sub:
                    seen.add(sub)
                nm = (d.get("name") or "").upper()
                if "," not in nm:
                    rej["bad_name"] += 1
                    continue
                last, rest = nm.split(",", 1)
                last = cl(last)
                toks = [t for t in re.split(r"[\s\.]+", rest) if t and t not in ("MR", "MS", "MRS", "DR", "HON")]
                if not toks:
                    continue
                cands = idx.get((last, toks[0]), [])
                if not cands:
                    rej["no_name"] += 1
                    continue
                stat["name_hit"] += 1
                iso = iso_date(d.get("dt") or "")
                if iso and iso < "2009-01-01":
                    stat["pre2009"] += 1
                    continue
                try:
                    amt = float(d.get("amt") or 0)
                except Exception:
                    rej["bad_amt"] += 1
                    continue
                if amt <= 0:
                    rej["nonpositive"] += 1
                    continue
                ew = set(W((d.get("emp") or "") + " " + (d.get("occ") or "")))
                empn = " ".join(re.findall(r"[A-Z0-9']+", (d.get("emp") or "").upper()))
                en = normorg(d.get("emp") or "")
                scored = []
                for pid, rw, phr, rn in cands:
                    if (rw & ew) or any(p in empn for p in phr):
                        c = "high_employer_matches_registrant"
                    elif LOBW.search((d.get("emp") or "") + " " + (d.get("occ") or "")):
                        c = "medium_lobbying_occupation"
                    elif PROW.search(d.get("occ") or "") and (d.get("st") or "") in ("DC", "VA", "MD"):
                        c = "low_dc_area_professional"
                    else:
                        c = None
                    if c:
                        scored.append((RANK[c], c, pid, rn))
                base = dict(
                    person_id="",
                    lobbyist="",
                    lobbyist_firm="",
                    match_confidence="",
                    bioguide=d.get("bio") or "",
                    committee_link=d.get("link") or "",
                    fec_committee_id=d.get("cmte") or "",
                    fec_contributor_name=d.get("name") or "",
                    city=d.get("city") or "",
                    state=d.get("st") or "",
                    employer=d.get("emp") or "",
                    occupation=d.get("occ") or "",
                    date=iso,
                    amount=d.get("amt") or "",
                    transaction_tp=d.get("tp") or "",
                    memo_cd=d.get("memo") or "",
                    memo_text=d.get("memo_text") or "",
                    fec_sub_id=sub,
                    fec_image_num=d.get("image") or "",
                    cycle="20" + cyc,
                    computed_at=NOW,
                    on_map="",
                )
                if not scored:
                    rej["no_employer_or_occupation_evidence"] += 1
                    continue
                best = min(s[0] for s in scored)
                top = [s for s in scored if s[0] == best]
                reason = ""
                if len(top) > 1:
                    reason = f"{len(top)} same-name LDA people tie at {top[0][1]}"
                elif len(cands) > 1 and best > 0:
                    reason = f"{len(cands)} same-name LDA people and best evidence only {top[0][1]}"
                elif best == 1 and en and en in regnorm and en not in top[0][3]:
                    reason = f"lobbying occupation but employer is a different LDA registrant ({regnorm[en]})"
                if reason:
                    rec = dict(base)
                    rec["candidate_person_ids"] = "|".join(s[2] for s in top)
                    rec["reason"] = reason
                    amb.append(rec)
                    stat["ambiguous"] += 1
                    continue
                s = top[0]
                stat[s[1]] += 1
                pid = s[2]
                pr = P[pid]
                rec = dict(base)
                rec["person_id"] = pid
                rec["lobbyist"] = pr.get("name") or ""
                rec["lobbyist_firm"] = pr.get("main_registrant") or ""
                rec["match_confidence"] = s[1]
                rec["on_map"] = "1" if pid in map_L else "0"
                if pid in map_L:
                    stat["on_map"] += 1
                else:
                    stat["off_map"] += 1
                out.append(rec)
        print(f"cycle {cyc} stream_rows {n} kept_so_far {len(out)}", flush=True)

    fields = [
        "person_id", "lobbyist", "lobbyist_firm", "match_confidence", "on_map",
        "bioguide", "committee_link", "fec_committee_id", "fec_contributor_name",
        "city", "state", "employer", "occupation", "date", "amount", "transaction_tp",
        "memo_cd", "memo_text", "fec_sub_id", "fec_image_num", "cycle", "computed_at",
    ]
    dest = OUT / "edges_itcont_lobbyist_2010_2022.csv.gz"
    with gzip.open(dest, "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in out:
            w.writerow({k: r.get(k, "") for k in fields})
    if amb:
        af = OUT / "itcont_ambiguous_2010_2022.csv.gz"
        af_fields = list(amb[0].keys())
        with gzip.open(af, "wt", newline="") as f:
            w = csv.DictWriter(f, fieldnames=af_fields)
            w.writeheader()
            w.writerows(amb)
    stats = dict(
        computed_at=NOW,
        stats=dict(stat),
        rejected=dict(rej),
        rows=len(out),
        on_map=stat["on_map"],
        off_map=stat["off_map"],
        people=len({r["person_id"] for r in out}),
        map_people=len({r["person_id"] for r in out if r["on_map"] == "1"}),
        ambiguous_rows=len(amb),
        cycles=cycles,
    )
    (OUT / "itcont_match_stats.json").write_text(json.dumps(stats, indent=2) + "\n")
    print(json.dumps(stats, indent=2), flush=True)


if __name__ == "__main__":
    cycles = sys.argv[1:] or ["10", "12", "14", "16", "18", "20", "22"]
    cycles = [c.zfill(2) for c in cycles]
    match_cycles(cycles)
