#!/usr/bin/env python3
"""Aggregate completed hist2009 LD-2 years into firm-client-quarter income
and dated rosters. Latest filing per (registrant, client, year, quarter)
wins (amendments). Only map firms (matched by registrant id or name) plus
Ballard. Safe to re-run; skips years without a .done sidecar unless
--partial is set."""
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
RAW = REPO / "full/hist2009/ld2/raw"
OUT = REPO / "full/hist2009/derived"
OUT.mkdir(parents=True, exist_ok=True)


def keep_prev(path):
    """Never delete: move an existing output aside as .prev_<timestamp> before rewriting."""
    path = Path(path)
    if path.exists():
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path.rename(path.with_name(path.name + f".prev_{ts}"))
    return path
V6 = REPO / "full/map/v6"
V7 = REPO / "full/map/v7"

QMAP = {
    "Q1": "Q1", "1A": "Q1", "1T": "Q1", "1AY": "Q1", "1TY": "Q1", "1@": "Q1", "1@Y": "Q1",
    "first_quarter": "Q1", "Q1Y": "Q1",
    "Q2": "Q2", "2A": "Q2", "2T": "Q2", "2AY": "Q2", "2TY": "Q2", "2@": "Q2", "2@Y": "Q2",
    "second_quarter": "Q2", "Q2Y": "Q2",
    "Q3": "Q3", "3A": "Q3", "3T": "Q3", "3AY": "Q3", "3TY": "Q3", "3@": "Q3", "3@Y": "Q3",
    "third_quarter": "Q3", "Q3Y": "Q3",
    "Q4": "Q4", "4A": "Q4", "4T": "Q4", "4AY": "Q4", "4TY": "Q4", "4@": "Q4", "4@Y": "Q4",
    "fourth_quarter": "Q4", "year_end": "Q4", "Q4Y": "Q4",
}


def norm(s: str) -> str:
    s = re.sub(r"[^A-Z0-9 ]", " ", (s or "").upper())
    s = re.sub(r"\b(LLP|LLC|INC|INCORPORATED|LTD|PC|PA|PLLC|LP|CO|COMPANY|CORP|CORPORATION|GROUP)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def period_of(filing_type: str, filing_period: str) -> str | None:
    t = (filing_type or "").upper()
    p = (filing_period or "").lower()
    if t in QMAP:
        return QMAP[t]
    if p in QMAP:
        return QMAP[p]
    return None


def q_ord(y, q) -> int:
    return int(y) * 4 + {"Q1": 0, "Q2": 1, "Q3": 2, "Q4": 3}.get(str(q), 0)


def load_map_firms() -> tuple[set[str], set[str], dict[str, str]]:
    """ids and normalized names of map R, plus 2023-26 fcq registrant ids."""
    ids = json.loads((V7 / "ids.json").read_text())
    rows = (V7 / "rows.txt").read_text().splitlines()
    idset: set[str] = set()
    names: set[str] = set()
    name_of: dict[str, str] = {}
    for ident, row in zip(ids, rows):
        if not row.startswith("R|"):
            continue
        name = row.split("|")[1]
        names.add(norm(name))
        if ident.startswith("R"):
            idset.add(ident[1:])
        idset.add(ident)
        name_of[norm(name)] = name
    fcq = V6 / "firm_client_quarter.csv"
    if fcq.exists():
        for r in csv.DictReader(open(fcq)):
            idset.add(str(r["registrant_id"]))
            names.add(norm(r["registrant"]))
            name_of[norm(r["registrant"])] = r["registrant"]
    # Ballard always
    idset.add("401104288")
    names.add(norm("BALLARD PARTNERS"))
    return idset, names, name_of


def want_filing(reg: dict, idset: set[str], names: set[str]) -> tuple[bool, str]:
    rid = str(reg.get("id") or "")
    house = str(reg.get("house_registrant_id") or "")
    nn = norm(reg.get("name") or "")
    if rid and rid in idset:
        return True, rid
    if house and house in idset:
        return True, house
    if nn and nn in names:
        return True, rid or house or nn
    return False, rid


def ingest(years: list[int], partial: bool = False) -> dict:
    idset, names, _ = load_map_firms()
    best = {}  # (rid, cid, y, q) -> (posted, rec_view)
    allbest = {}  # all registrants: (rid, cid, y, q) -> (posted, income, expenses, rn, cn)
    nread = nskip = nwant = 0
    used_years = []
    for y in years:
        path = RAW / f"ld2_{y}.jsonl.gz"
        done = RAW / f"ld2_{y}.done"
        if not path.exists():
            print(f"missing {path}", flush=True)
            continue
        if not done.exists() and not partial:
            print(f"skip {y} not done", flush=True)
            continue
        used_years.append(y)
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
                reg = rec.get("registrant") or {}
                # all-registrant client spend (outside income + in-house expenses), latest filing wins
                _cl = rec.get("client") or {}
                _q = period_of(rec.get("filing_type") or "", rec.get("filing_period") or "")
                if _q:
                    _k = (str(reg.get("id") or ""), str(_cl.get("id") or _cl.get("client_id") or ""), int(rec.get("filing_year") or y), _q)
                    _posted = rec.get("dt_posted") or ""
                    _prev = allbest.get(_k)
                    if not _prev or _posted > _prev[0]:
                        def _f(x):
                            try:
                                return float(x) if x not in (None, "") else None
                            except Exception:
                                return None
                        allbest[_k] = (_posted, _f(rec.get("income")), _f(rec.get("expenses")), reg.get("name") or "", _cl.get("name") or "")
                ok, rid = want_filing(reg, idset, names)
                if not ok or not rid:
                    continue
                nwant += 1
                year = rec.get("filing_year") or y
                q = period_of(rec.get("filing_type") or "", rec.get("filing_period") or "")
                if not year or not q:
                    continue
                client = rec.get("client") or {}
                cid = str(client.get("client_id") or client.get("id") or "")
                posted = rec.get("dt_posted") or wrap.get("f") or ""
                key = (str(rid), cid, int(year), q)
                prev = best.get(key)
                if prev and posted <= prev[0]:
                    continue
                inc = rec.get("income")
                try:
                    incf = float(inc) if inc not in (None, "") else 0.0
                except Exception:
                    incf = 0.0
                lobs = []
                for act in rec.get("lobbying_activities") or []:
                    for lob in act.get("lobbyists") or []:
                        p = lob.get("lobbyist") or lob
                        lid = str(p.get("id") or "")
                        fn = (p.get("first_name") or "").strip()
                        ln = (p.get("last_name") or "").strip()
                        nick = (p.get("nickname") or "").strip()
                        if lid or fn or ln:
                            lobs.append((lid, fn, ln, nick))
                best[key] = (posted, {
                    "rid": str(rid),
                    "rn": reg.get("name") or "",
                    "house": str(reg.get("house_registrant_id") or ""),
                    "cid": cid,
                    "cn": client.get("name") or "",
                    "inc": incf,
                    "lobs": lobs,
                })
        print(f"year {y} read {nread} map-filings {nwant} keys {len(best)}", flush=True)

    fcq = {}
    fc_name = {}
    firm_name = {}
    # roster appearances: rid,lid -> list of (y,q)
    appear = collections.defaultdict(list)
    lobbyist_name = {}
    for (rid, cid, y, q), (posted, rec) in best.items():
        firm_name[rid] = rec["rn"] or firm_name.get(rid, "")
        if cid:
            fc_name[(rid, cid)] = rec["cn"] or fc_name.get((rid, cid), "")
            fcq[(rid, cid, y, q)] = rec["inc"]
        for lid, fn, ln, nick in rec["lobs"]:
            if not lid:
                continue
            appear[(rid, lid)].append((y, q))
            if lid not in lobbyist_name and (fn or ln):
                lobbyist_name[lid] = (fn + " " + ln).strip()

    tag = f"{min(used_years)}_{max(used_years)}" if used_years else "none"
    fcq_path = OUT / f"firm_client_quarter_{tag}.csv"
    with keep_prev(fcq_path).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["registrant_id", "registrant", "client_id", "client", "year", "quarter", "income"])
        nfcq = 0
        for (rid, cid, y, q), inc in sorted(fcq.items()):
            if inc <= 0:
                continue
            w.writerow([rid, firm_name.get(rid, ""), cid, fc_name.get((rid, cid), ""), y, q, f"{inc:.2f}"])
            nfcq += 1

    ros_path = OUT / f"firm_roster_dated_{tag}.csv"
    with keep_prev(ros_path).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["registrant_id", "registrant", "lda_lobbyist_id", "lobbyist", "first_year", "first_q", "last_year", "last_q", "n_filings"])
        nros = 0
        for (rid, lid), qs in sorted(appear.items()):
            qs_sorted = sorted(qs, key=lambda t: q_ord(t[0], t[1]))
            fy, fq = qs_sorted[0]
            ly, lq = qs_sorted[-1]
            w.writerow([rid, firm_name.get(rid, ""), lid, lobbyist_name.get(lid, ""), fy, fq, ly, lq, len(qs_sorted)])
            nros += 1

    qros_path = OUT / f"firm_roster_quarters_{tag}.csv"
    with keep_prev(qros_path).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["registrant_id", "registrant", "lda_lobbyist_id", "lobbyist", "year", "quarter", "n_filings"])
        nqros = 0
        for (rid, lid), qs in sorted(appear.items()):
            cnt = collections.Counter(qs)
            for (y, q), n in sorted(cnt.items(), key=lambda t: q_ord(t[0][0], t[0][1])):
                w.writerow([rid, firm_name.get(rid, ""), lid, lobbyist_name.get(lid, ""), y, q, n])
                nqros += 1

    # all-registrant client spend by year: outside-firm income and in-house (self-filer) expenses
    cs = collections.defaultdict(lambda: [0.0, 0.0, set(), ""])
    reg_tot = collections.defaultdict(lambda: [0.0, ""])
    for (rid, cid, y, q), (posted, inc, exp, rn, cn) in allbest.items():
        key = (cid, y)
        rec = cs[key]
        rec[3] = cn or rec[3]
        if exp is not None and inc is None:
            rec[1] += exp
        elif inc:
            rec[0] += inc
            rec[2].add(rid)
        if inc:
            reg_tot[(rid, y)][0] += inc
        reg_tot[(rid, y)][1] = rn or reg_tot[(rid, y)][1]
    cs_path = OUT / f"client_spend_by_year_{tag}.csv"
    with keep_prev(cs_path).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["client_id", "client", "year", "outside_firm_income", "inhouse_expenses", "n_outside_registrants", "computed_at"])
        now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
        for (cid, y), (inc, exp, regs, cn) in sorted(cs.items()):
            if inc <= 0 and exp <= 0:
                continue
            w.writerow([cid, cn, y, f"{inc:.2f}", f"{exp:.2f}", len(regs), now])
    rt_path = OUT / f"registrant_income_by_year_{tag}.csv"
    with keep_prev(rt_path).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["registrant_id", "registrant", "year", "income"])
        for (rid, y), (inc, rn) in sorted(reg_tot.items()):
            if inc > 0:
                w.writerow([rid, rn, y, f"{inc:.2f}"])
    def _nar(cn):
        u = (cn or "").upper()
        return "NATIONAL ASSOCIATION" in u and "REALTOR" in u
    nar_all = {}
    for (cid, y), (inc, exp, regs, cn) in cs.items():
        if _nar(cn):
            d = nar_all.setdefault(str(y), {"outside_firm_income": 0.0, "inhouse_expenses": 0.0})
            d["outside_firm_income"] += inc
            d["inhouse_expenses"] += exp
    ballard_all = {}
    for (rid, y), (inc, rn) in reg_tot.items():
        if rid == "401104288" or (rn or "").upper().strip() == "BALLARD PARTNERS":
            ballard_all[str(y)] = ballard_all.get(str(y), 0.0) + inc

    # Ballard / NAR year totals
    def year_tot(pred):
        out = collections.Counter()
        for (rid, cid, y, q), inc in fcq.items():
            if pred(rid, firm_name.get(rid, ""), fc_name.get((rid, cid), "")):
                out[int(y)] += inc
        return {str(k): v for k, v in sorted(out.items())}

    ballard = year_tot(lambda rid, rn, cn: "BALLARD PARTNERS" == (rn or "").upper() or rid == "401104288")
    nar = year_tot(lambda rid, rn, cn: "NATIONAL ASSOCIATION" in (cn or "").upper() and "REALTOR" in (cn or "").upper())
    stats = dict(
        computed_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        years=used_years,
        nread=nread,
        nskip=nskip,
        nwant=nwant,
        nkeys=len(best),
        fcq_rows=nfcq,
        roster_rows=nros,
        fcq_path=str(fcq_path),
        roster_path=str(ros_path),
        roster_quarters_path=str(qros_path),
        roster_quarter_rows=nqros,
        ballard_ld2_by_year=ballard,
        ballard_ld2_total=sum(ballard.values()),
        nar_client_ld2_by_year=nar,
        nar_client_ld2_total=sum(nar.values()),
        client_spend_path=str(cs_path),
        client_spend_key="global_client_id",
        registrant_income_path=str(rt_path),
        ballard_all_registrants_by_year=ballard_all,
        nar_all_registrants_by_year=nar_all,
    )
    keep_prev(OUT / f"ld2_ingest_{tag}.json").write_text(json.dumps(stats, indent=2) + "\n")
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
