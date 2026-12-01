#!/usr/bin/env python3
"""Build v7 graph: full 2023-26 lobbyist contribs, uncapped typ 50, lifted
top-N remainders in X, committee assignments 111-119, itpas2/itoth 2010-22,
Obama-era WH visitor ties. Writes artifacts under full/map/v7/."""
from __future__ import annotations

import collections
import csv
import datetime
import gzip
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

REPO = Path("/workspace/gop-lobby-graph")
V6 = REPO / "full/map/v6"
OUT = REPO / "full/map/v7"
OUT.mkdir(parents=True, exist_ok=True)
BULK = REPO / "full/money_all/raw/fec_bulk"
NMON = 216
CAP = 7000.0

# typ we rebuild from source (drop old to avoid double-count)
REBUILD = {0, 1, 2, 3, 23, 50}

def b36(n: int) -> str:
    chars = "0123456789abcdefghijklmnopqrstuvwxyz"
    n = int(n)
    if n <= 0:
        return "0"
    out = []
    while n:
        n, r = divmod(n, 36)
        out.append(chars[r])
    return "".join(reversed(out))


def b36s(s: str) -> int:
    return int(s, 36) if s else 0


def m36(m: int) -> str:
    return b36(m).zfill(2)


def month_of(y: int, m: int) -> int:
    return max(0, min(NMON - 1, (int(y) - 2009) * 12 + int(m) - 1))


def parse_date(d: str) -> tuple[int, int] | None:
    d = (d or "").strip()
    if not d:
        return None
    if re.match(r"^\d{8}$", d):
        # MMDDYYYY
        mm, yyyy = int(d[:2]), int(d[4:8])
        if 1 <= mm <= 12 and 2009 <= yyyy <= 2026:
            return yyyy, mm
        # YYYYMMDD
        yyyy, mm = int(d[:4]), int(d[4:6])
        if 1 <= mm <= 12 and 2009 <= yyyy <= 2026:
            return yyyy, mm
        return None
    if re.match(r"^\d{4}-\d{2}", d):
        return int(d[:4]), int(d[5:7])
    if "/" in d:
        p = d.replace("-", "/").split("/")
        try:
            if len(p[0]) == 4:
                return int(p[0]), int(p[1])
            y = int(p[-1])
            if y < 100:
                y += 2000
            return y, int(p[0])
        except Exception:
            return None
    return None


def congress_span(cong: int) -> tuple[int, int]:
    # 111th: 2009-01 .. 2010-12
    start_year = 1789 + 2 * (cong - 1)  # 111 -> 2009
    r0 = month_of(start_year, 1)
    r1 = month_of(start_year + 1, 12)
    return r0, r1


class Graph:
    def __init__(self):
        self.rows: list[str] = []
        self.ids: list[str] = []
        self.lay: list[str] = []
        self.idx: dict[str, int] = {}
        # (s,t,ty) -> rec
        self.E: dict[tuple[int, int, int], dict] = {}
        self.old_drawn: set[tuple[int, int, int]] = set()

    def load_v6(self) -> None:
        self.rows = (V6 / "rows.txt").read_text().splitlines()
        self.ids = json.loads((V6 / "ids.json").read_text())
        self.lay = (V6 / "lay.txt").read_text().split()
        self.idx = {i: n for n, i in enumerate(self.ids)}
        assert len(self.rows) == len(self.ids) == len(self.lay)
        e_toks = (V6 / "es.txt").read_text().split()
        x_toks = (V6 / "ixe.txt").read_text().split()
        # dated map by ALLE index
        dated = {}
        for tok in (V6 / "dt.txt").read_text().split():
            if not tok:
                continue
            # idx36 + kind + body
            i = 0
            # find first non-alnum after leading base36? kind is + or ~
            plus = tok.find("+")
            til = tok.find("~")
            if plus>0 and (til<0 or plus<til):
                idx, body = int(tok[:plus], 36), tok[plus+1:]
                months = collections.Counter()
                for part in body.split(","):
                    if len(part) < 3:
                        continue
                    months[int(part[:2], 36)] += int(part[2:], 36)
                dated[idx] = ("m", months)
            elif til>0:
                idx = int(tok[:til], 36)
                rest = tok[til+1:]
                r0, r1 = int(rest[:2], 36), int(rest[2:4], 36)
                dated[idx] = ("s", (r0, r1))
        def parse(toks, drawn, offset):
            for j, tok in enumerate(toks):
                a = tok.split(".")
                s_, t_, ty = b36s(a[0]), b36s(a[1]), b36s(a[2])
                v = b36s(a[3])
                c = int(a[4]) if len(a) > 4 else 0
                rec = self.E.setdefault((s_, t_, ty), {"v": 0, "c": 9, "months": collections.Counter(), "span": None, "drawn": False})
                rec["v"] += v
                rec["c"] = min(rec["c"], c)
                if drawn:
                    rec["drawn"] = True
                    self.old_drawn.add((s_, t_, ty))
                d = dated.get(offset + j)
                if d and d[0] == "m":
                    rec["months"].update(d[1])
                elif d and d[0] == "s":
                    if rec["span"] is None:
                        rec["span"] = d[1]
                    else:
                        rec["span"] = (min(rec["span"][0], d[1][0]), max(rec["span"][1], d[1][1]))
        parse(e_toks, True, 0)
        parse(x_toks, False, len(e_toks))
        for k in list(self.E):
            if k[2] in REBUILD:
                del self.E[k]
        print(f"v6 nodes {len(self.rows)} edges kept {len(self.E)} (after drop rebuild typs)", flush=True)

    def add_node(self, ident: str, kind: str, name: str, lean: str, sub: str, draw: bool = False, mets: str = "0") -> int:
        if ident in self.idx:
            return self.idx[ident]
        i = len(self.rows)
        name = (name or ident)[:80]
        if draw:
            # shouldn't generally draw new uncapped nodes
            row = f"{kind}|{name}|{lean}|{sub}||||{mets}"
        else:
            row = f"{kind}|{name}|{lean}|{sub}||||{mets}"
        self.rows.append(row)
        self.ids.append(ident)
        # indexed layout token: park off-map but LAY is still required 1:1
        # use a compact reserved slot; vis uses n.d from empty row x,y
        self.lay.append("0.0.0.x")
        self.idx[ident] = i
        return i

    def is_drawn_node(self, i: int) -> bool:
        a = self.rows[i].split("|")
        return bool(a[4])  # x present

    def add_e(self, s: int, t: int, ty: int, v: float, c: int = 0, month: int | None = None, span: tuple[int, int] | None = None, drawn: bool | None = None) -> None:
        if s is None or t is None or s < 0 or t < 0:
            return
        v = float(v or 0)
        if v <= 0 and ty in {0, 1, 2, 3, 4, 6, 8, 20, 21, 22, 23, 24, 46, 50}:
            return
        if v <= 0:
            v = 1
        rec = self.E.setdefault((s, t, ty), {"v": 0.0, "c": 9, "months": collections.Counter(), "span": None, "drawn": False})
        rec["v"] += v
        rec["c"] = min(rec["c"], int(c))
        if month is not None:
            rec["months"][int(month)] += v
        if span is not None:
            if rec["span"] is None:
                rec["span"] = span
            else:
                rec["span"] = (min(rec["span"][0], span[0]), max(rec["span"][1], span[1]))
        if drawn is True or (s, t, ty) in self.old_drawn:
            rec["drawn"] = True

    def emit(self) -> dict:
        es, ixe, dt = [], [], []
        # stable order: old drawn first-ish, then by typ
        # typ 1/2 pro-rata crumbs: keep >= $50 (old drawn cap was top-2 and $250)
        for k in list(self.E):
            if k[2] in (1, 2) and self.E[k]["v"] < 50 and not self.E[k]["drawn"]:
                del self.E[k]
        items = sorted(self.E.items(), key=lambda kv: (not kv[1]["drawn"], kv[0][2], -kv[1]["v"], kv[0][0], kv[0][1]))
        drawn_list, x_list = [], []
        for k, rec in items:
            if rec["drawn"] and self.is_drawn_node(k[0]) and self.is_drawn_node(k[1]):
                drawn_list.append((k, rec))
            else:
                rec["drawn"] = False
                x_list.append((k, rec))
        def enc_one(k, rec, idx):
            s, t, ty = k
            v = int(round(rec["v"]))
            if v < 0:
                v = 0
            c = 0 if rec["c"] >= 9 else rec["c"]
            tok = f"{b36(s)}.{b36(t)}.{b36(ty)}.{b36(v)}"
            if c:
                tok += f".{c}"
            # date
            months = rec["months"]
            if months:
                pairs = sorted((m, int(round(val))) for m, val in months.items() if val > 0)
                # Year rollup for money-like types to keep the Page loadable
                if k[2] in {0, 1, 2, 3, 4, 6, 8, 20, 21, 22, 23, 24, 46, 47, 48, 50} or len(pairs) > 8:
                    years = collections.Counter()
                    for m, val in pairs:
                        years[m - (m % 12)] += val
                    pairs = sorted(years.items())
                body = ",".join(m36(m) + b36(val) for m, val in pairs if val > 0)
                if body:
                    dt.append(b36(idx) + "+" + body)
            elif rec["span"]:
                r0, r1 = rec["span"]
                dt.append(b36(idx) + "~" + m36(r0) + m36(r1))
            return tok
        for i, (k, rec) in enumerate(drawn_list):
            es.append(enc_one(k, rec, i))
        n_e = len(es)
        for j, (k, rec) in enumerate(x_list):
            ixe.append(enc_one(k, rec, n_e + j))
        (OUT / "rows.txt").write_text("\n".join(self.rows) + "\n")
        json.dump(self.ids, open(OUT / "ids.json", "w"))
        (OUT / "lay.txt").write_text(" ".join(self.lay))
        (OUT / "es.txt").write_text(" ".join(es))
        (OUT / "ixe.txt").write_text(" ".join(ixe))
        (OUT / "dt.txt").write_text(" ".join(dt))
        meta = dict(
            computed_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
            nodes=len(self.rows),
            n_E=len(es),
            n_X=len(ixe),
            n_DT=len(dt),
            row_bytes=sum(len(r) + 1 for r in self.rows),
            es_bytes=sum(len(t) + 1 for t in es),
            ixe_bytes=sum(len(t) + 1 for t in ixe),
            dt_bytes=sum(len(t) + 1 for t in dt),
        )
        # rough page delta vs v6 855k: new rows+edges+dt vs old
        json.dump(meta, open(OUT / "patch_meta.json", "w"), indent=2)
        print("emit", meta, flush=True)
        return meta


def conf_of(s: str) -> int:
    s = (s or "").lower()
    if "high" in s:
        return 0
    if "medium" in s:
        return 1
    return 2


def load_legislator_maps():
    gov2bio, fec2bio = {}, {}
    for fn in ("legislators-current.json", "legislators-historical.json"):
        recs = json.loads((REPO / "raw" / fn).read_text())
        for rec in recs:
            bio = (rec.get("id") or {}).get("bioguide")
            if not bio:
                continue
            gid = (rec.get("id") or {}).get("govtrack")
            if gid is not None:
                gov2bio[str(gid)] = bio
            for cand in rec.get("id", {}).get("fec") or []:
                fec2bio[cand] = bio
    return gov2bio, fec2bio


def add_contribs(g: Graph) -> dict:
    """(a) typ 0 / 3 / 23 / 1 / 2 from 2023-26 money files for map lobbyists."""
    L = {}  # person_id -> index
    M = {}  # bioguide -> index
    pac = {}  # C######## -> index
    for ident, i in g.idx.items():
        k = g.rows[i].split("|")[0]
        if k == "L" and ident.startswith("L"):
            L[ident[1:]] = i
        elif k == "M" and ident.startswith("M"):
            M[ident[1:]] = i
        elif k in {"S", "C"}:
            cid = ident[1:] if ident[:1] in "SC" and ident[1:2] == "C" else ident
            if cid.startswith("C") and cid[1:2].isdigit():
                pac[cid] = i

    stats = collections.Counter()
    # FEC individual -> members (typ 0)
    path = REPO / "full/money_all/edges_fec_all.csv.gz"
    with gzip.open(path, "rt") as f:
        for r in csv.DictReader(f):
            li, mi = L.get(r["person_id"]), M.get(r["bioguide"])
            if li is None or mi is None:
                continue
            raw = float(r["amount"] or 0)
            if raw <= 0:
                continue
            v = min(raw, CAP)
            d = parse_date(r["date"])
            mo = month_of(*d) if d else None
            g.add_e(li, mi, 0, v, conf_of(r.get("match_confidence")), mo)
            stats["fec_rows"] += 1
            stats["fec_usd"] += v
    # LD-203, skip dups of FEC
    path = REPO / "full/money_all/edges_ld203_all_dedup.csv.gz"
    with gzip.open(path, "rt") as f:
        for r in csv.DictReader(f):
            if r.get("dup_of_fec_sub_id"):
                continue
            li, mi = L.get(r["person_id"]), M.get(r["bioguide"])
            if li is None or mi is None:
                continue
            raw = float(r["amount"] or 0)
            if raw <= 0:
                continue
            w = 1.0
            if (r.get("payee_kind") or "") == "party_or_party_jfc":
                w *= 0.5
            if (r.get("contributor_kind") or "") != "self":
                w *= 0.5
            v = min(raw, CAP) * w
            d = parse_date(r["date"])
            mo = month_of(*d) if d else None
            g.add_e(li, mi, 0, v, conf_of(r.get("match_method") or "medium"), mo)
            stats["ld203_rows"] += 1
            stats["ld203_usd"] += v
    # lobbyist -> PAC (typ 3) or super PAC (typ 23)
    path = REPO / "full/money_all/edges_lobbyist_to_pac_all.csv.gz"
    with gzip.open(path, "rt") as f:
        for r in csv.DictReader(f):
            li = L.get(r["person_id"])
            pid = r.get("fec_committee_id") or ""
            ti = pac.get(pid)
            if li is None or ti is None:
                continue
            raw = float(r["usd"] or 0)
            if raw <= 0:
                continue
            v = min(raw, CAP)
            d = parse_date(r["date"])
            mo = month_of(*d) if d else None
            kind = (g.rows[ti].split("|")[0])
            ty = 23 if kind == "S" else 3
            g.add_e(li, ti, ty, v, conf_of(r.get("match_confidence")), mo)
            stats["pac_rows"] += 1
            stats["pac_usd"] += v
    # indirect / JFC (typ 1, 2)
    p = REPO / "full/money_all/edges_indirect_lobbyist_pac_member.csv"
    if p.exists():
        with p.open() as f:
            for r in csv.DictReader(f):
                li, mi = L.get(r["person_id"]), M.get(r["bioguide"])
                if li is None or mi is None:
                    continue
                a = float(r.get("indirect_pac_direct_usd") or 0)
                j = float(r.get("jfc_split_usd") or 0)
                if a > 0:
                    g.add_e(li, mi, 1, a, 1)
                    stats["pacind_usd"] += a
                if j > 0:
                    g.add_e(li, mi, 2, j, 1)
                    stats["jfc_usd"] += j
    print("contribs", dict(stats), flush=True)
    return dict(stats)


def add_typ50(g: Graph) -> dict:
    """(b) uncapped firm→client typ 50, indexed K nodes, dated by quarter."""
    # map registrant names / ids to R index
    def norm(s):
        return re.sub(r"[^a-z0-9]+", "", (s or "").lower())
    R_by_name = {}
    R_by_ident = {}
    for ident, i in g.idx.items():
        if g.rows[i].split("|")[0] != "R":
            continue
        R_by_name[norm(g.rows[i].split("|")[1])] = i
        R_by_ident[ident] = i
        if ident.startswith("R"):
            R_by_ident[ident[1:]] = i
    # existing K by norm name and by ident
    K_by_name = {}
    for ident, i in g.idx.items():
        if g.rows[i].split("|")[0] == "K":
            K_by_name[norm(g.rows[i].split("|")[1])] = i
            K_by_name[norm(ident[1:] if ident.startswith("K") else ident)] = i

    fcq = list(csv.DictReader(open(V6 / "firm_client_quarter.csv")))
    stats = collections.Counter()
    unmatched_f = set()
    for r in fcq:
        fi = R_by_ident.get(r["registrant_id"]) or R_by_name.get(norm(r["registrant"]))
        if fi is None:
            unmatched_f.add(r["registrant"])
            continue
        inc = float(r["income"] or 0)
        if inc <= 0:
            continue
        cname = (r["client"] or r["client_id"] or "Unknown client").strip()
        cid = r["client_id"] or norm(cname)
        ki = K_by_name.get(norm(cname)) or K_by_name.get(norm(cid))
        if ki is None:
            ident = "K" + (cid if not str(cid).startswith("K") else cid)
            # keep ident unique
            if ident in g.idx:
                ki = g.idx[ident]
            else:
                ki = g.add_node(ident, "K", cname, "U", "Client")
            K_by_name[norm(cname)] = ki
            K_by_name[norm(cid)] = ki
            stats["new_K"] += 1
        y = int(r["year"])
        qs = str(r["quarter"]).upper().replace("Q","")
        q = int(qs)
        mo = month_of(y, (q - 1) * 3 + 1)
        # existing typ 50 for this pair that was drawn stays drawn
        g.add_e(fi, ki, 50, inc, 0, mo)
        stats["q_rows"] += 1
        stats["income"] += inc
        stats["pairs"] += 0
    # unique pairs
    stats["pairs"] = sum(1 for s, t, ty in g.E if ty == 50)
    print("typ50", dict(stats), "unmatched firms", len(unmatched_f), flush=True)
    return dict(stats)


def lift_remaining(g: Graph) -> dict:
    """(c) lift leftover top-N caps into X: typ 4 remainder, typ 6 bundling, typ 42 travel, typ 19/20 FARA."""
    M = {ident[1:]: i for ident, i in g.idx.items() if g.rows[i].split("|")[0] == "M" and ident.startswith("M")}
    pac = {}
    for ident, i in g.idx.items():
        k = g.rows[i].split("|")[0]
        if k in {"S", "C"}:
            cid = ident[1:] if ident[:1] in "SC" else ident
            if cid.startswith("C"):
                pac[cid] = i
    L = {ident[1:]: i for ident, i in g.idx.items() if g.rows[i].split("|")[0] == "L" and ident.startswith("L")}
    stats = collections.Counter()
    # typ 4 PAC -> member from existing all-file (will also add historical pas2 later; skip 24/26 overlap by using this for 23-26 only if we add pas2 10-22 separately)
    p = REPO / "full/money_all/edges_pac_to_member_all.csv"
    alt = REPO / "full/money_all/edges_pac_to_member_all.csv.gz"
    fh = p.open() if p.exists() else (gzip.open(alt, "rt") if alt.exists() else None)
    if fh:
        with fh:
            for r in csv.DictReader(fh):
                if r.get("category") not in ("direct_contribution", "direct_inkind", "", None) and r.get("category") not in {"direct_contribution", "direct_inkind"}:
                    # some files use 'category'
                    if r.get("category") and "direct" not in (r.get("category") or ""):
                        continue
                cid = r.get("committee_id") or r.get("fec_committee_id") or ""
                bio = r.get("bioguide") or ""
                si, ti = pac.get(cid), M.get(bio)
                if si is None or ti is None:
                    continue
                v = float(r.get("usd") or r.get("amount") or 0)
                if v <= 0:
                    continue
                d = parse_date(r.get("date") or r.get("transaction_date") or "")
                mo = month_of(*d) if d else None
                g.add_e(si, ti, 4, v, 0, mo)
                stats["typ4"] += v
    # bundling typ 6
    bp = REPO / "full/money_all/edges_bundling_all.csv"
    if bp.exists():
        with bp.open() as f:
            for r in csv.DictReader(f):
                if r.get("scored") not in ("True", "true", "1"):
                    continue
                bio = r.get("bioguide") or ""
                ti = M.get(bio)
                if ti is None:
                    continue
                nm = r.get("matched_registrant") or r.get("bundler") or ""
                ident = "B" + re.sub(r"[^A-Z0-9]", "", (nm or "").upper())[:40]
                if ident not in g.idx:
                    # only attach existing bundler nodes
                    continue
                v = float(r.get("usd") or r.get("amount") or r.get("bundled_usd") or 0)
                if v <= 0:
                    continue
                d = parse_date(r.get("date") or "")
                mo = month_of(*d) if d else None
                g.add_e(g.idx[ident], ti, 6, v, 0, mo)
                stats["typ6"] += v
    # travel typ 42: existing file already on graph (capped); add any pair/year from the csv
    tp = REPO / "full/ethics/edges_travel_sponsor_to_member.csv"
    if tp.exists():
        # sponsor nodes are N or similar; match by name
        N_by = {}
        for ident, i in g.idx.items():
            if g.rows[i].split("|")[0] in {"N", "K"}:
                N_by[re.sub(r"[^a-z0-9]+", "", g.rows[i].split("|")[1].lower())] = i
        with tp.open() as f:
            for r in csv.DictReader(f):
                ti = M.get(r.get("bioguide") or "")
                sp = re.sub(r"[^a-z0-9]+", "", (r.get("sponsor") or r.get("lda_org_name") or "").lower())
                si = N_by.get(sp)
                if si is None or ti is None:
                    continue
                n = float(r.get("n_trips") or 1)
                # years field
                years = re.findall(r"20\d{2}", r.get("years") or "")
                if years:
                    for y in years:
                        g.add_e(si, ti, 42, n / len(years), 0, month_of(int(y), 6))
                else:
                    g.add_e(si, ti, 42, n, 0)
                stats["typ42"] += n
    # 2018-2022 House travel XML
    gov2bio, _ = load_legislator_maps()
    # house travel xml uses bioguide? existing builder used member name match. We'll parse XML and use name+bioguide if present.
    for y in range(2018, 2023):
        zpath = REPO / "full/hist2009/travel/raw" / f"{y}Travel.zip"
        if not zpath.exists():
            continue
        with zipfile.ZipFile(zpath) as z:
            names = [n for n in z.namelist() if n.lower().endswith(".xml")]
            if not names:
                continue
            root = ET.parse(z.open(names[0])).getroot()
            for gtag in list(root):
                # Gift travel filings: attributes Traveler, Member, Sponsor, dates, maybe Bioguide
                attr = {k.lower(): v for k, v in gtag.attrib.items()}
                bio = attr.get("bioguide") or attr.get("bioguideid") or ""
                if not bio:
                    # skip if we can't map; name match later if needed
                    continue
                ti = M.get(bio)
                if ti is None:
                    continue
                spn = attr.get("travelsponsor") or attr.get("sponsor") or ""
                if not spn:
                    continue
                ident = "N" + re.sub(r"[^A-Z0-9]", "", spn.upper())[:40]
                if ident not in g.idx:
                    si = g.add_node(ident, "N", spn.title(), "U", "Travel sponsor")
                else:
                    si = g.idx[ident]
                dep = attr.get("departuredate") or attr.get("departure") or ""
                d = parse_date(dep) or (y, 6)
                g.add_e(si, ti, 42, 1, 0, month_of(*d) if d else month_of(y, 6))
                stats["travel_xml"] += 1
    print("lift", dict(stats), flush=True)
    return dict(stats)


def add_committees(g: Graph) -> dict:
    """(d) typ 52 committee assignments 111-119 from GovTrack XML."""
    gov2bio, _ = load_legislator_maps()
    M = {ident[1:]: i for ident, i in g.idx.items() if g.rows[i].split("|")[0] == "M" and ident.startswith("M")}
    H = {ident[1:]: i for ident, i in g.idx.items() if g.rows[i].split("|")[0] == "H" and ident.startswith("H")}
    stats = collections.Counter()
    folder = REPO / "full/hist2009/committees/govtrack"
    for cong in range(111, 120):
        p = folder / f"{cong}.xml"
        if not p.exists():
            continue
        root = ET.parse(p).getroot()
        r0, r1 = congress_span(cong)
        for comm in root.findall("committee"):
            code = comm.attrib.get("code") or ""
            name = comm.attrib.get("displayname") or code
            if not code:
                continue
            hi = H.get(code)
            if hi is None:
                hi = g.add_node("H" + code, "H", name, "U", code)
                H[code] = hi
                stats["new_H"] += 1
            for mem in comm.findall("member"):
                gid = mem.attrib.get("id") or ""
                bio = gov2bio.get(str(gid))
                if not bio:
                    stats["no_bio"] += 1
                    continue
                mi = M.get(bio)
                if mi is None:
                    stats["bio_not_on_map"] += 1
                    continue
                role = (mem.attrib.get("role") or "").lower()
                # membership
                g.add_e(mi, hi, 52, 1, 0, span=(r0, r1))
                stats["assign"] += 1
                if role in {"chairman", "chair", "ranking member", "ranking"}:
                    # typ 31 already may exist; still record dated chair span in typ 31 if not present as dated
                    g.add_e(mi, hi, 31, 1, 0, span=(r0, r1))
                    stats["chair"] += 1
            for sub in comm.findall("subcommittee"):
                scode = sub.attrib.get("code") or (code + (sub.attrib.get("subcommittee-thomas-id") or sub.attrib.get("thomas-id") or ""))
                sname = sub.attrib.get("displayname") or scode
                # skip creating a node per subcommittee to limit size; assignments stay on parent
                for mem in sub.findall("member"):
                    gid = mem.attrib.get("id") or ""
                    bio = gov2bio.get(str(gid))
                    mi = M.get(bio) if bio else None
                    if mi is None:
                        continue
                    g.add_e(mi, hi, 52, 1, 1, span=(r0, r1))  # medium: subcommittee rolled to parent
                    stats["subassign"] += 1
        stats[f"c{cong}"] += 1
    print("committees", dict(stats), flush=True)
    return dict(stats)


def add_pas2_oth(g: Graph) -> dict:
    """(e) typ 4 from itpas2 2010-2022 and typ 46 from itoth 2010-2022 (map endpoints only)."""
    _, fec2bio = load_legislator_maps()
    M = {ident[1:]: i for ident, i in g.idx.items() if g.rows[i].split("|")[0] == "M" and ident.startswith("M")}
    pac = {}
    for ident, i in g.idx.items():
        k = g.rows[i].split("|")[0]
        if k in {"S", "C"}:
            cid = ident[1:] if ident[:1] in "SC" else ident
            if cid.startswith("C"):
                pac[cid] = i
    # also cand_id -> M via fec2bio
    stats = collections.Counter()
    KEEP_PAS = {"24K", "24A", "24C"}
    KEEP_OTH = {"18G", "18K", "24Z", "22Z", "17R", "17Z"}

    def unzip_lines(zpath, inner):
        proc_ok = True
        try:
            with zipfile.ZipFile(zpath) as z:
                name = inner if inner in z.namelist() else z.namelist()[0]
                with z.open(name) as f:
                    for raw in f:
                        yield raw.decode("latin-1", "replace").rstrip("\n")
        except Exception as e:
            print("zip err", zpath, e, flush=True)

    for y in range(10, 23, 2):
        z = BULK / f"pas2{y}.zip"
        if not z.exists():
            continue
        n = k = 0
        for line in unzip_lines(z, "itpas2.txt"):
            n += 1
            a = line.split("|")
            if len(a) < 17:
                continue
            if a[19] if len(a) > 19 and a[5] else "" == "X":
                continue
            # memo cd index 19
            if len(a) > 19 and a[19] == "X":
                continue
            if a[5] not in KEEP_PAS:
                continue
            cmte, cand = a[0], a[16]
            si = pac.get(cmte)
            bio = fec2bio.get(cand)
            ti = M.get(bio) if bio else None
            if si is None or ti is None:
                continue
            try:
                amt = float(a[14] or 0)
            except ValueError:
                continue
            if amt <= 0:
                continue
            d = parse_date(a[13])
            mo = month_of(*d) if d else None
            g.add_e(si, ti, 4, amt, 0, mo)
            k += 1
            stats["pas2_usd"] += amt
        stats["pas2_rows"] += k
        print(f"  pas2 {y} scanned {n} kept {k}", flush=True)

        z = BULK / f"oth{y}.zip"
        if not z.exists():
            continue
        n = k = 0
        for line in unzip_lines(z, "itoth.txt"):
            n += 1
            a = line.split("|")
            if len(a) < 16:
                continue
            if len(a) > 18 and a[18] == "X":
                continue
            if a[5] not in KEEP_OTH:
                continue
            cmte, other = a[0], a[15]
            si, ti = pac.get(cmte), pac.get(other)
            if si is None or ti is None or si == ti:
                continue
            try:
                amt = float(a[14] or 0)
            except ValueError:
                continue
            if amt <= 0:
                continue
            d = parse_date(a[13])
            mo = month_of(*d) if d else None
            g.add_e(si, ti, 46, amt, 0, mo)
            k += 1
            stats["oth_usd"] += amt
        stats["oth_rows"] += k
        print(f"  oth {y} scanned {n} kept {k}", flush=True)
    print("pas2/oth", dict(stats), flush=True)
    return dict(stats)


def add_obama_wh(g: Graph) -> dict:
    """(f) typ 38 Obama WAVES name matches to White House node."""
    import io
    import sys
    sys.path.insert(0, str(REPO / "full"))
    try:
        from nicks import NICK
    except Exception:
        NICK = {}
    wh = g.idx.get("AWhite House and EOP")
    if wh is None:
        print("no WH node", flush=True)
        return {}
    SUF = {"JR", "SR", "II", "III", "IV"}
    def cl(s):
        tks = [x for x in re.split(r"[\s\.]+", (s or "").upper().strip()) if x and x not in SUF]
        return " ".join(tks)
    pool: dict[tuple[str, str], list[int]] = collections.defaultdict(list)
    def add_pair(la, fi, i):
        la, fi = cl(la), cl(fi)
        if not (la and fi):
            return
        fi0 = fi.split()[0]
        variants = {fi0} | set(NICK.get(fi0, [])) | {k for k, vs in NICK.items() if fi0 in vs}
        for v in variants:
            pool[(la, v)].append(i)
    for ident, i in g.idx.items():
        if g.rows[i].split("|")[0] != "L":
            continue
        nm = g.rows[i].split("|")[1]
        if "," in nm:
            la, rest = nm.split(",", 1)
            fi = rest.strip().split()[0] if rest.strip() else ""
        else:
            parts = nm.split()
            if len(parts) < 2:
                continue
            fi, la = parts[0], parts[-1]
        add_pair(la, fi, i)
    pa = REPO / "full/money_all/people_all.csv"
    if pa.exists():
        with pa.open() as f:
            for r in csv.DictReader(f):
                ident = "L" + r["person_id"]
                i = g.idx.get(ident)
                if i is None:
                    continue
                name = r.get("name") or ""
                if "," in name:
                    la, rest = name.split(",", 1)
                    fi = rest.strip().split()[0] if rest.strip() else ""
                else:
                    p = name.split()
                    if len(p) < 2:
                        continue
                    fi, la = p[0], p[-1]
                add_pair(la, fi, i)
    uniq = {}
    ambiguous = 0
    for k, vs in pool.items():
        s = list(dict.fromkeys(vs))
        if len(s) == 1:
            uniq[k] = s[0]
        else:
            ambiguous += 1
    lasts = {la for la, fi in uniq}
    stats = collections.Counter()
    stats["pool"] = len(uniq)
    stats["ambiguous_names"] = ambiguous
    folder = REPO / "full/hist2009/wh/raw"
    for zpath in sorted(folder.glob("*.zip")):
        with zipfile.ZipFile(zpath) as z:
            names = [n for n in z.namelist() if n.lower().endswith(".csv") and not n.startswith("__") and "/." not in n]
            if not names:
                continue
            with z.open(names[0]) as fb:
                text = io.TextIOWrapper(fb, encoding="latin-1", errors="replace", newline=None)
                reader = csv.DictReader(text)
                n = k = 0
                fields = None
                for r in reader:
                    n += 1
                    if fields is None:
                        fields = {kk.lower().replace(" ", "_"): kk for kk in r.keys()}
                    def get(*cands):
                        low = {(kk or "").lower().replace(" ", "_"): (r[kk] or "") for kk in r if kk}
                        for c in cands:
                            key = c.lower().replace(" ", "_")
                            if key in low:
                                return low[key]
                            if key in fields and fields[key] in r:
                                return r[fields[key]] or ""
                        return ""
                    toa = (get("TOA") or "").strip()
                    cancel = (get("APPT_CANCEL_DATE") or "").strip()
                    if cancel and not toa:
                        continue
                    la = cl(get("NAMELAST"))
                    if not la or la not in lasts:
                        continue
                    fi_cl = cl(get("NAMEFIRST"))
                    fi = fi_cl.split()[0] if fi_cl else ""
                    li = uniq.get((la, fi))
                    if li is None:
                        continue
                    start = get("APPT_START_DATE") or get("TOA") or get("APPT_MADE_DATE")
                    d = parse_date(start)
                    if not d:
                        continue
                    mo = month_of(*d)
                    g.add_e(li, wh, 38, 1, 2, mo)
                    k += 1
                stats["rows_scanned"] += n
                stats["matches"] += k
                print(f"  WH {zpath.name} scanned {n} matches {k}", flush=True)
    print("obama WH", dict(stats), flush=True)
    return dict(stats)


def validations(g: Graph) -> dict:
    """Ballard, NAR, Fairshake, Qatar snapshot from the new graph."""
    def usd_out(i, tys):
        s = collections.defaultdict(float)
        for (ss, t, ty), rec in g.E.items():
            if ss == i and ty in tys:
                if rec["months"]:
                    for m, v in rec["months"].items():
                        y = 2009 + m // 12
                        s[y] += v
                else:
                    s["undated"] += rec["v"]
        return dict(s)
    def usd_all(i, tys):
        tot = 0
        for (ss, t, ty), rec in g.E.items():
            if (ss == i or t == i) and ty in tys:
                tot += rec["v"]
        return tot
    out = {}
    b = g.idx.get("R7070")
    brian = g.idx.get("L65360")
    if b is not None:
        typ50 = usd_out(b, {50})
        out["ballard_ld2_by_year"] = typ50
        out["ballard_ld2_total"] = sum(typ50.values())
        # roster money typ 0/3/23 from members of typ 49
        lobs = []
        for (s, t, ty), rec in g.E.items():
            if ty == 49 and (s == b or t == b):
                li = t if s == b else s
                lobs.append(li)
        by = collections.defaultdict(float)
        brian_y = collections.defaultdict(float)
        for li in lobs:
            for (s, t, ty), rec in g.E.items():
                if s != li or ty not in {0, 1, 2, 3, 23}:
                    continue
                if rec["months"]:
                    for m, v in rec["months"].items():
                        y = 2009 + m // 12
                        by[y] += v
                        if li == brian:
                            brian_y[y] += v
                else:
                    by["undated"] += rec["v"]
                    if li == brian:
                        brian_y["undated"] += rec["v"]
        out["ballard_roster_money_by_year"] = dict(by)
        out["brian_money_by_year"] = dict(brian_y)
        out["ballard_roster_on_map"] = len(set(lobs))
    # Fairshake
    fs = g.idx.get("SC00835959")
    if fs is not None:
        out["fairshake_spent_ie"] = usd_all(fs, {21, 22, 47, 48})  # includes received? usd_all both ends
        spent = sum(rec["v"] for (s, t, ty), rec in g.E.items() if s == fs and ty in {21, 22, 47, 48})
        recd = sum(rec["v"] for (s, t, ty), rec in g.E.items() if t == fs and ty in {24, 0, 3, 23})
        xfer = sum(rec["v"] for (s, t, ty), rec in g.E.items() if s == fs and ty == 46)
        out["fairshake"] = dict(spent_ie=spent, received=recd, xfer_out=xfer)
    q = g.idx.get("FEmbassy of the State of Qatar")
    if q is not None:
        money = sum(rec["v"] for (s, t, ty), rec in g.E.items() if (s == q or t == q) and ty in {0, 3, 4, 20, 21, 22, 23, 24, 50})
        fara = sum(1 for (s, t, ty), rec in g.E.items() if (s == q or t == q) and ty in {17, 18, 19, 20})
        out["qatar"] = dict(money=money, fara_ties=fara)
    # NAR
    nar_ids = [g.idx[k] for k in g.idx if "REALTOR" in k.upper() or "C00488742" in k or k.endswith("NATIONAL ASSOCIATION REALTORS")]
    nar = {}
    for i in nar_ids:
        ident, name = g.ids[i], g.rows[i].split("|")[1]
        by = collections.defaultdict(float)
        tot = 0
        for (s, t, ty), rec in g.E.items():
            if s != i and t != i:
                continue
            if ty not in {0, 3, 4, 6, 21, 22, 23, 24, 46, 47, 48, 50}:
                continue
            tot += rec["v"]
            if rec["months"]:
                for m, v in rec["months"].items():
                    # cycle = year + year%2
                    y = 2009 + m // 12
                    cyc = y if y % 2 == 0 else y + 1
                    by[cyc] += v
        nar[ident] = dict(name=name, total=tot, by_cycle=dict(by))
    out["nar"] = nar
    json.dump(out, open(OUT / "validation.json", "w"), indent=2, default=str)
    print("validation written", flush=True)
    return out


def main():
    g = Graph()
    g.load_v6()
    a = add_contribs(g)
    b = add_typ50(g)
    c = lift_remaining(g)
    d = add_committees(g)
    e = add_pas2_oth(g)
    f = add_obama_wh(g)
    meta = g.emit()
    val = validations(g)
    summary = dict(contribs=a, typ50=b, lift=c, committees=d, pas2_oth=e, obama=f, emit=meta)
    json.dump(summary, open(OUT / "build_stats.json", "w"), indent=2, default=str)
    print("ALL_DONE", json.dumps(summary, default=str)[:2000], flush=True)


if __name__ == "__main__":
    main()
