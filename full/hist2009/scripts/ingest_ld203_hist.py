#!/usr/bin/env python3
"""Turn completed hist2009 LD-203 years into typ-0-ready rows for map
lobbyists, using the same honoree/payee member match as ld203_edges_all.py.
Only FECA items. Half-weight party/JFC and non-self contributors at graph
add time. Skips years without a .done sidecar unless --partial."""
from __future__ import annotations

import argparse
import collections
import csv
import datetime
import gzip
import json
import re
import sys
from pathlib import Path

REPO = Path("/workspace/gop-lobby-graph")
RAW = REPO / "full/hist2009/ld203/raw"
OUT = REPO / "full/hist2009/derived"
OUT.mkdir(parents=True, exist_ok=True)


def keep_prev(path):
    """Never delete: move an existing output aside as .prev_<timestamp> before rewriting."""
    path = Path(path)
    if path.exists():
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path.rename(path.with_name(path.name + f".prev_{ts}"))
    return path
# names_all inserts '..' on import (CWD-relative); run from money_all so gopnames/partylex resolve
sys.path.insert(0, str(REPO / "full"))
sys.path.insert(0, str(REPO / "full/money_all"))
import os
os.chdir(REPO / "full/money_all")
from names_all import match  # noqa: E402

NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
PARTY = re.compile(
    r"NATIONAL REPUBLICAN|NRSC|NRCC|REPUBLICAN NATIONAL|RNC\b|REPUBLICAN PARTY|GOP\b|"
    r"SENATE LEADERSHIP FUND|CONGRESSIONAL LEADERSHIP FUND|PROTECT THE HOUSE|"
    r"MAJORITY COMMITTEE|SENATE REPUBLICAN|DCCC|DSCC|\bDNC\b|DEMOCRATIC CONGRESSIONAL|"
    r"DEMOCRATIC SENATORIAL|DEMOCRATIC NATIONAL|DEMOCRATIC PARTY|DEMOCRATIC STATE|"
    r"HOUSE MAJORITY PAC|SENATE MAJORITY PAC|HOUSE DEMOCRAT|SENATE DEMOCRAT",
    re.I,
)


def pkind(p: str) -> str:
    if PARTY.search(p or ""):
        return "party_or_party_jfc"
    if re.search(r"VICTORY|JOINT|TEAM ", p or "", re.I):
        return "jfc_or_victory"
    if re.search(r"PAC\b|LEADERSHIP|FUND\b|MAJORITY|POLITICAL ACTION", p or "", re.I) and not re.search(
        r"FOR (CONGRESS|SENATE)", p or "", re.I
    ):
        return "leadership_pac_or_other_pac"
    return "candidate_committee"


def load_people():
    P = {r["person_id"]: r for r in csv.DictReader(open(REPO / "full/money_all/people_all.csv"))}
    lid2p = {}
    for r in P.values():
        for i in (r.get("person_key") or "").split("|"):
            if i.strip():
                lid2p[i.strip()] = r["person_id"]
    ids = json.loads((REPO / "full/map/v7/ids.json").read_text())
    rows = (REPO / "full/map/v7/rows.txt").read_text().splitlines()
    map_L = set()
    for ident, row in zip(ids, rows):
        if row.startswith("L|") and ident.startswith("L"):
            map_L.add(ident[1:])
            lid2p.setdefault(ident[1:], ident[1:])
            if ident[1:] not in P:
                a = row.split("|")
                P[ident[1:]] = {"person_id": ident[1:], "name": a[1], "person_key": ident[1:]}
    return P, lid2p, map_L


def ingest(years: list[int], partial: bool = False) -> dict:
    P, lid2p, map_L = load_people()
    out, nread, nitems, nskip = [], 0, 0, 0
    used = []
    seen = set()
    stat = collections.Counter()
    for y in years:
        path = RAW / f"ld203_{y}.jsonl.gz"
        done = RAW / f"ld203_{y}.done"
        if not path.exists():
            print(f"missing {path}", flush=True)
            continue
        if not done.exists() and not partial:
            print(f"skip {y} not done", flush=True)
            continue
        used.append(y)
        with gzip.open(path, "rt") as f:
            for line in f:
                if not line.strip():
                    continue
                nread += 1
                try:
                    wrap = json.loads(line)
                except Exception:
                    nskip += 1
                    continue
                rec = wrap.get("raw") or wrap
                if (rec.get("filer_type") or "") != "lobbyist":
                    continue
                lob = rec.get("lobbyist") or {}
                lid = str(lob.get("id") or "")
                pid = lid2p.get(lid)
                if not pid or pid not in map_L:
                    # also try name? skip — typ 0 is for map L only
                    continue
                uuid = rec.get("filing_uuid") or ""
                for i, it in enumerate(rec.get("contribution_items") or []):
                    nitems += 1
                    tp = (it.get("contribution_type") or "").lower()
                    if tp and tp != "feca":
                        stat["non_feca"] += 1
                        continue
                    payee = it.get("payee_name") or ""
                    hon = it.get("honoree_name") or ""
                    amt = it.get("amount") or ""
                    dt = it.get("date") or ""
                    contrib = it.get("contributor_name") or ""
                    m, why = match(hon, payee)
                    if not m:
                        stat["no_member"] += 1
                        continue
                    k = (pid, (payee or "").upper().strip(), str(amt), str(dt))
                    if k in seen:
                        stat["dup"] += 1
                        continue
                    seen.add(k)
                    p = P[pid]
                    out.append(dict(
                        person_id=pid,
                        lda_lobbyist_id=lid,
                        lobbyist=p.get("name") or "",
                        bioguide=m[0],
                        member_party=m[1],
                        match_method=m[2],
                        contribution_type=tp or "feca",
                        contributor=contrib,
                        contributor_kind="self" if (contrib or "").strip().upper() in ("SELF", "", "SELF.") or (contrib or "").upper() in (p.get("name") or "").upper() else "pac_or_other",
                        payee_kind=pkind(payee),
                        payee=payee,
                        honoree=hon,
                        amount=amt,
                        date=dt,
                        filing_uuid=uuid,
                        year=rec.get("filing_year") or y,
                        computed_at=NOW,
                    ))
                    stat["kept"] += 1
        print(f"year {y} read {nread} kept {stat['kept']}", flush=True)

    tag = f"{min(used)}_{max(used)}" if used else "none"
    dest = OUT / f"edges_ld203_{tag}.csv"
    if out:
        with keep_prev(dest).open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
            w.writeheader()
            w.writerows(out)
    stats = dict(computed_at=NOW, years=used, nread=nread, nskip=nskip, nitems=nitems, rows=len(out), people=len({r["person_id"] for r in out}), stat=dict(stat), path=str(dest) if out else "")
    keep_prev(OUT / f"ld203_ingest_{tag}.json").write_text(json.dumps(stats, indent=2) + "\n")
    print(json.dumps(stats, indent=2), flush=True)
    return stats


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("years", nargs="*", type=int)
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--from", dest="y0", type=int, default=2009)
    ap.add_argument("--to", dest="y1", type=int, default=2022)
    args = ap.parse_args()
    years = args.years or list(range(args.y0, args.y1 + 1))
    ingest(years, partial=args.partial)
