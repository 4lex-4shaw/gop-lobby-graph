#!/usr/bin/env python3
"""v8: add itcont 2010-2022 typ 0/3/23 for map lobbyists; optionally merge
historical typ 50 / dated typ 49 from ingested LD-2 years. Loads v7,
never drops unrelated edges, emits D/Y/Q/H/C/A/T/~ date kinds (not +)."""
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
V7 = REPO / "full/map/v7"
V6 = REPO / "full/map/v6"
OUT = REPO / "full/map/v10/base"
OUT.mkdir(parents=True, exist_ok=True)
NMON = 216
CAP = 7000.0
# typ 49/50 are rebuilt only when hist CSVs are passed in
# typ 0/3/23 are extended (not dropped); 2023-26 rows stay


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
        mm, yyyy = int(d[:2]), int(d[4:8])
        if 1 <= mm <= 12 and 2009 <= yyyy <= 2026:
            return yyyy, mm
        yyyy, mm = int(d[:4]), int(d[4:6])
        if 1 <= mm <= 12 and 2009 <= yyyy <= 2026:
            return yyyy, mm
        return None
    if re.match(r"^\d{4}-\d{2}", d):
        y, m = int(d[:4]), int(d[5:7])
        if 2009 <= y <= 2026 and 1 <= m <= 12:
            return y, m
        return None
    return None


def q_to_month(y, q) -> int:
    qs = str(q).upper()
    mm = {"Q1": 1, "1": 1, "Q2": 4, "2": 4, "Q3": 7, "3": 7, "Q4": 10, "4": 10}.get(qs, 1)
    return month_of(int(y), mm)


def norm(s: str) -> str:
    s = re.sub(r"[^A-Z0-9 ]", " ", (s or "").upper())
    s = re.sub(r"\b(LLP|LLC|INC|INCORPORATED|LTD|PC|PA|PLLC|LP|CO|COMPANY|CORP|CORPORATION|GROUP)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def conf_of(s: str) -> int:
    s = (s or "").lower()
    if "high" in s:
        return 0
    if "medium" in s:
        return 1
    return 2


class Graph:
    def __init__(self):
        self.rows: list[str] = []
        self.ids: list[str] = []
        self.lay: list[str] = []
        self.idx: dict[str, int] = {}
        self.E: dict[tuple[int, int, int], dict] = {}
        self.old_drawn: set[tuple[int, int, int]] = set()

    def load(self, src: Path) -> None:
        self.rows = (src / "rows.txt").read_text().splitlines()
        self.ids = json.loads((src / "ids.json").read_text())
        self.lay = (src / "lay.txt").read_text().split()
        self.idx = {i: n for n, i in enumerate(self.ids)}
        assert len(self.rows) == len(self.ids) == len(self.lay)
        e_toks = (src / "es.txt").read_text().split()
        x_toks = (src / "ixe.txt").read_text().split()
        dated = {}
        for tok in (src / "dt.txt").read_text().split():
            if not tok:
                continue
            m = re.match(r"^([0-9a-z]+)(.)(.*)$", tok)
            if not m:
                continue
            idx, kind, body = int(m.group(1), 36), m.group(2), m.group(3)
            if kind == "~":
                if len(body) >= 4:
                    dated[idx] = ("s", (int(body[:2], 36), int(body[2:4], 36)), kind, body)
            else:
                months = collections.Counter()
                for part in body.split(","):
                    if len(part) < 3:
                        continue
                    months[int(part[:2], 36)] += int(part[2:], 36)
                dated[idx] = ("m", months, kind, body)

        def parse(toks, drawn, offset):
            for j, tok in enumerate(toks):
                a = tok.split(".")
                s_, t_, ty = b36s(a[0]), b36s(a[1]), b36s(a[2])
                v = b36s(a[3])
                c = int(a[4]) if len(a) > 4 else 0
                rec = self.E.setdefault(
                    (s_, t_, ty),
                    {"v": 0.0, "c": 9, "months": collections.Counter(), "span": None, "drawn": False, "raw_dt": None, "touched": False},
                )
                rec["v"] += v
                rec["c"] = min(rec["c"], c)
                if drawn:
                    rec["drawn"] = True
                    self.old_drawn.add((s_, t_, ty))
                d = dated.get(offset + j)
                if not d:
                    continue
                rec["raw_dt"] = (d[2], d[3])
                if d[0] == "m":
                    rec["months"].update(d[1])
                else:
                    if rec["span"] is None:
                        rec["span"] = d[1]
                    else:
                        rec["span"] = (min(rec["span"][0], d[1][0]), max(rec["span"][1], d[1][1]))

        parse(e_toks, True, 0)
        parse(x_toks, False, len(e_toks))
        print(f"loaded {src} nodes {len(self.rows)} edges {len(self.E)}", flush=True)

    def drop_types(self, tys: set[int]) -> int:
        n = 0
        for k in list(self.E):
            if k[2] in tys:
                del self.E[k]
                n += 1
        return n

    def add_node(self, ident: str, kind: str, name: str, lean: str, sub: str, mets: str = "0") -> int:
        if ident in self.idx:
            return self.idx[ident]
        i = len(self.rows)
        self.rows.append(f"{kind}|{(name or ident)[:80]}|{lean}|{sub}||||{mets}")
        self.ids.append(ident)
        self.lay.append("0.0.0.x")
        self.idx[ident] = i
        return i

    def is_drawn_node(self, i: int) -> bool:
        a = self.rows[i].split("|")
        return bool(a[4])

    def add_e(self, s: int, t: int, ty: int, v: float, c: int = 0, month: int | None = None, span: tuple[int, int] | None = None, drawn: bool | None = None) -> None:
        if s is None or t is None or s < 0 or t < 0:
            return
        v = float(v or 0)
        if v <= 0 and ty in {0, 1, 2, 3, 4, 6, 8, 20, 21, 22, 23, 24, 46, 50}:
            return
        if v <= 0:
            v = 1
        rec = self.E.setdefault(
            (s, t, ty),
            {"v": 0.0, "c": 9, "months": collections.Counter(), "span": None, "drawn": False, "raw_dt": None, "touched": False},
        )
        rec["v"] += v
        rec["c"] = min(rec["c"], int(c))
        rec["touched"] = True
        rec["raw_dt"] = None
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
            v = max(0, int(round(rec["v"])))
            c = 0 if rec["c"] >= 9 else rec["c"]
            tok = f"{b36(s)}.{b36(t)}.{b36(ty)}.{b36(v)}"
            if c:
                tok += f".{c}"
            if rec.get("raw_dt") and not rec.get("touched"):
                kind, body = rec["raw_dt"]
                dt.append(b36(idx) + kind + body)
                return tok
            months = rec["months"]
            if months:
                pairs = sorted((m, int(round(val))) for m, val in months.items() if val > 0)
                kind = "D"
                if ty in {0, 1, 2, 3, 4, 6, 8, 20, 21, 22, 23, 24, 46, 47, 48, 50} or len(pairs) > 8:
                    years = collections.Counter()
                    for m, val in pairs:
                        years[m - (m % 12)] += val
                    pairs = sorted(years.items())
                    kind = "Y"
                body = ",".join(m36(m) + b36(val) for m, val in pairs if val > 0)
                if body:
                    dt.append(b36(idx) + kind + body)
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
        json.dump(meta, open(OUT / "patch_meta.json", "w"), indent=2)
        print("emit", meta, flush=True)
        return meta


def maps(g: Graph):
    L, M, pac = {}, {}, {}
    R_by_ident, R_by_name = {}, {}
    K_by_name, L_by_name = {}, {}
    for ident, i in g.idx.items():
        k = g.rows[i].split("|")[0]
        name = g.rows[i].split("|")[1]
        if k == "L" and ident.startswith("L"):
            L[ident[1:]] = i
            L_by_name[norm(name)] = i
        elif k == "M" and ident.startswith("M"):
            M[ident[1:]] = i
        elif k in {"S", "C"}:
            cid = ident[1:] if ident[:1] in "SC" and ident[1:2] == "C" else ident
            if cid.startswith("C") and len(cid) > 1 and cid[1].isdigit():
                pac[cid] = i
        elif k == "R":
            R_by_ident[ident] = i
            if ident.startswith("R"):
                R_by_ident[ident[1:]] = i
            R_by_name[norm(name)] = i
        elif k == "K":
            K_by_name[norm(name)] = i
            K_by_name[norm(ident[1:] if ident.startswith("K") else ident)] = i
    return L, M, pac, R_by_ident, R_by_name, K_by_name, L_by_name


def add_itcont(g: Graph) -> dict:
    L, M, pac, *_ = maps(g)
    path = REPO / "full/hist2009/indiv_stream/edges_itcont_lobbyist_2010_2022.csv.gz"
    stats = collections.Counter()
    by_year = collections.Counter()
    brian = collections.Counter()
    with gzip.open(path, "rt") as f:
        for r in csv.DictReader(f):
            if r.get("on_map") != "1":
                continue
            li = L.get(r["person_id"])
            if li is None:
                stats["no_L"] += 1
                continue
            d = parse_date(r["date"])
            if not d:
                stats["bad_date"] += 1
                continue
            y, mo = d
            if y < 2009 or y > 2022:
                # 2023-26 already in v7 typ 0
                stats["out_of_hist_window"] += 1
                continue
            try:
                raw = float(r["amount"] or 0)
            except Exception:
                continue
            if raw <= 0:
                continue
            v = min(raw, CAP)
            month = month_of(y, mo)
            c = conf_of(r.get("match_confidence"))
            bio = r.get("bioguide") or ""
            cmte = r.get("fec_committee_id") or ""
            if bio and bio in M:
                g.add_e(li, M[bio], 0, v, c, month)
                stats["typ0"] += 1
                stats["typ0_usd"] += v
                by_year[y] += v
                if r["person_id"] == "65360":
                    brian[y] += v
            elif cmte in pac:
                kind = g.rows[pac[cmte]].split("|")[0]
                ty = 23 if kind == "S" else 3
                g.add_e(li, pac[cmte], ty, v, c, month)
                stats[f"typ{ty}"] += 1
                stats[f"typ{ty}_usd"] += v
            else:
                stats["no_target"] += 1
    out = dict(stats)
    out["typ0_usd_by_year"] = {str(k): v for k, v in sorted(by_year.items())}
    out["brian_typ0_usd_by_year"] = {str(k): v for k, v in sorted(brian.items())}
    print("itcont", out, flush=True)
    return out



def load_itcont_fec_index() -> dict:
    """(person_id, bioguide, rounded amount) -> list of dates for LD-203 dedup."""
    path = REPO / "full/hist2009/indiv_stream/edges_itcont_lobbyist_2010_2022.csv.gz"
    idx: dict[tuple, list] = collections.defaultdict(list)
    if not path.exists():
        return idx
    with gzip.open(path, "rt") as f:
        for r in csv.DictReader(f):
            if r.get("on_map") != "1":
                continue
            if (r.get("memo_cd") or "") == "X":
                continue
            d = parse_date(r.get("date") or "")
            if not d:
                continue
            try:
                amt = round(float(r["amount"] or 0))
            except Exception:
                continue
            iso = f"{d[0]:04d}-{d[1]:02d}-01"
            # keep y-m-d if the source has a day
            rawd = (r.get("date") or "").strip()
            if re.match(r"^\d{4}-\d{2}-\d{2}", rawd):
                iso = rawd[:10]
            elif re.match(r"^\d{8}$", rawd):
                if int(rawd[:2]) <= 12:
                    iso = f"{rawd[4:8]}-{rawd[0:2]}-{rawd[2:4]}"
                else:
                    iso = f"{rawd[0:4]}-{rawd[4:6]}-{rawd[6:8]}"
            idx[(r["person_id"], r.get("bioguide") or "", amt)].append(iso)
    return idx


def is_fec_dup(r: dict, fec_idx: dict) -> bool:
    if r.get("dup_of_fec_sub_id"):
        return True
    d = parse_date(r.get("date") or "")
    if not d:
        return False
    try:
        amt = round(float(r["amount"] or 0))
    except Exception:
        return False
    rawd = (r.get("date") or "").strip()
    try:
        if re.match(r"^\d{4}-\d{2}-\d{2}", rawd):
            dl = datetime.date.fromisoformat(rawd[:10])
        else:
            dl = datetime.date(d[0], d[1], 1)
    except Exception:
        return False
    for iso in fec_idx.get((r.get("person_id") or "", r.get("bioguide") or "", amt), []):
        try:
            df = datetime.date.fromisoformat(iso[:10])
        except Exception:
            continue
        if abs((df - dl).days) <= 3:
            return True
    return False


def add_ld203(g: Graph, paths: list[Path]) -> dict:
    L, M, pac, *_ = maps(g)
    fec_idx = load_itcont_fec_index()
    stats = collections.Counter()
    for p in paths:
        if not p or not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            li, mi = L.get(r["person_id"]), M.get(r["bioguide"])
            if li is None or mi is None:
                stats["no_node"] += 1
                continue
            d = parse_date(r["date"])
            if not d:
                stats["bad_date"] += 1
                continue
            y, mo = d
            if y < 2009 or y > 2022:
                stats["out_of_window"] += 1
                continue
            if is_fec_dup(r, fec_idx):
                stats["dup_of_fec"] += 1
                continue
            try:
                raw = float(r["amount"] or 0)
            except Exception:
                continue
            if raw <= 0:
                continue
            w = 1.0
            if (r.get("payee_kind") or "") == "party_or_party_jfc":
                w *= 0.5
            if (r.get("contributor_kind") or "") != "self":
                w *= 0.5
            v = min(raw, CAP) * w
            g.add_e(li, mi, 0, v, conf_of(r.get("match_method") or "medium"), month_of(y, mo))
            stats["rows"] += 1
            stats["usd"] += v
    print("ld203", dict(stats), flush=True)
    return dict(stats)

def build_firm_alias(g: Graph, R_by_ident: dict, R_by_name: dict) -> dict[str, int]:
    """Map LDA registrant ids (e.g. 401104288) onto map R indexes (e.g. R7070)."""
    alias: dict[str, int] = {}
    fcq = V6 / "firm_client_quarter.csv"
    if fcq.exists():
        for r in csv.DictReader(open(fcq)):
            rid = str(r.get("registrant_id") or "")
            if not rid:
                continue
            if rid in R_by_ident:
                alias[rid] = R_by_ident[rid]
                continue
            fi = R_by_name.get(norm(r.get("registrant") or ""))
            if fi is not None:
                alias[rid] = fi
    if "R7070" in g.idx:
        alias.setdefault("401104288", g.idx["R7070"])
        alias.setdefault("7070", g.idx["R7070"])
    return alias


def resolve_firm(r: dict, R_by_ident: dict, R_by_name: dict, alias: dict) -> int | None:
    rid = str(r.get("registrant_id") or "")
    fi = R_by_ident.get(rid) or alias.get(rid)
    if fi is None:
        fi = R_by_name.get(norm(r.get("registrant") or ""))
    return fi


def merge_csv_fcq(paths: list[Path]) -> list[dict]:
    rows, seen = [], set()
    for p in paths:
        if not p or not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            key = (r["registrant_id"], r["client_id"], str(r["year"]), str(r["quarter"]))
            if key in seen:
                continue
            seen.add(key)
            rows.append(r)
    return rows


def add_typ50(g: Graph, fcq_paths: list[Path]) -> dict:
    """Rebuild typ 50 from combined quarterly CSVs (uncapped, indexed K)."""
    dropped = g.drop_types({50})
    L, M, pac, R_by_ident, R_by_name, K_by_name, L_by_name = maps(g)
    alias = build_firm_alias(g, R_by_ident, R_by_name)
    stats = collections.Counter()
    stats["dropped"] = dropped
    unmatched_f = set()
    ballard = collections.Counter()
    nar = collections.Counter()
    by_year = collections.Counter()
    import os
    MIN_K = float(os.environ.get("MIN_K_USD", "0"))
    rows_all = merge_csv_fcq(fcq_paths)
    ctot = collections.Counter()
    for r in rows_all:
        try:
            ctot[norm(r.get("client") or r.get("client_id") or "")] += float(r["income"] or 0)
        except Exception:
            pass
    other_i = None
    stats["min_k_usd"] = MIN_K
    for r in rows_all:
        fi = resolve_firm(r, R_by_ident, R_by_name, alias)
        if fi is None:
            unmatched_f.add(r.get("registrant") or r.get("registrant_id") or "?")
            continue
        _cn = norm(r.get("client") or r.get("client_id") or "")
        if MIN_K > 0 and K_by_name.get(_cn) is None and ctot[_cn] < MIN_K:
            try:
                _inc = float(r["income"] or 0)
            except Exception:
                continue
            if _inc <= 0:
                continue
            if other_i is None:
                other_i = g.add_node("KOTHER_LD2", "K", f"Smaller LD-2 clients (combined; under ${int(MIN_K):,} in 2009-2026)", "U", "Client")
            g.add_e(fi, other_i, 50, _inc, 0, q_to_month(r["year"], r["quarter"]))
            stats["other_rows"] += 1
            stats["other_income"] += _inc
            stats["income"] += _inc
            _y = int(r["year"]); by_year[_y] += _inc
            if (r.get("registrant") or "").upper() == "BALLARD PARTNERS" or r["registrant_id"] == "401104288":
                ballard[_y] += _inc
            continue
        try:
            inc = float(r["income"] or 0)
        except Exception:
            continue
        if inc <= 0:
            continue
        cid = str(r.get("client_id") or "")
        cname = r.get("client") or cid or "Client"
        ident = "K" + re.sub(r"[^A-Z0-9]+", "", (cname or "").upper())[:40]
        if not ident.startswith("K") or len(ident) < 2:
            ident = "K" + (cid or "X")
        ki = K_by_name.get(norm(cname))
        if ki is None:
            ki = g.add_node(ident, "K", cname, "U", "Client")
            K_by_name[norm(cname)] = ki
            K_by_name[norm(ident[1:])] = ki
            stats["new_K"] += 1
        mo = q_to_month(r["year"], r["quarter"])
        g.add_e(fi, ki, 50, inc, 0, mo)
        stats["pairs_rows"] += 1
        stats["income"] += inc
        y = int(r["year"])
        by_year[y] += inc
        rn = (r.get("registrant") or "").upper()
        if rn == "BALLARD PARTNERS" or r["registrant_id"] == "401104288":
            ballard[y] += inc
        cn = (r.get("client") or "").upper()
        if "NATIONAL ASSOCIATION" in cn and "REALTOR" in cn:
            nar[y] += inc
    out = dict(stats)
    out["unmatched_firms"] = len(unmatched_f)
    out["income_by_year"] = {str(k): v for k, v in sorted(by_year.items())}
    out["ballard_ld2_by_year"] = {str(k): v for k, v in sorted(ballard.items())}
    out["nar_client_ld2_by_year"] = {str(k): v for k, v in sorted(nar.items())}
    print("typ50", out, flush=True)
    return out


def _quarters_in_span(y0, q0, y1, q1):
    a = q_ord_ym(y0, q0)
    b = q_ord_ym(y1, q1)
    if b < a:
        a, b = b, a
    out = []
    for x in range(a, b + 1):
        y, qi = divmod(x, 4)
        out.append((y, ("Q1", "Q2", "Q3", "Q4")[qi]))
    return out


def q_ord_ym(y, q) -> int:
    qs = str(q).upper()
    qi = {"Q1": 0, "1": 0, "Q2": 1, "2": 1, "Q3": 2, "3": 2, "Q4": 3, "4": 3}.get(qs, 0)
    return int(y) * 4 + qi


def add_typ49(g: Graph, roster_paths: list[Path]) -> dict:
    """Replace typ 49 with per-quarter/year months so firm moves (and gaps) apply."""
    dropped = g.drop_types({49})
    L, M, pac, R_by_ident, R_by_name, K_by_name, L_by_name = maps(g)
    alias = build_firm_alias(g, R_by_ident, R_by_name)
    stats = collections.Counter()
    stats["dropped"] = dropped
    months: dict[tuple[int, int], collections.Counter] = collections.defaultdict(collections.Counter)
    filled_pairs: set[tuple[int, int]] = set()
    # prefer quarter-grain files so first-last spans do not fill employment gaps
    paths = [p for p in roster_paths if p and p.exists()]
    qpaths = [p for p in paths if "quarter" in p.name]
    dpaths = [p for p in paths if p not in qpaths]
    def resolve_pair(r):
        fi = resolve_firm(r, R_by_ident, R_by_name, alias)
        li = L.get(r.get("lda_lobbyist_id") or "")
        if li is None:
            li = L_by_name.get(norm(r.get("lobbyist") or ""))
        return fi, li

    for p in qpaths:
        for r in csv.DictReader(open(p)):
            fi, li = resolve_pair(r)
            if fi is None or li is None:
                stats["unmatched"] += 1
                continue
            try:
                mo = q_to_month(r["year"], r["quarter"])
                nfil = int(float(r.get("n_filings") or 1))
            except Exception:
                continue
            months[(fi, li)][mo] += max(1, nfil)
            filled_pairs.add((fi, li))
            stats["quarter_rows"] += 1
    for p in dpaths:
        for r in csv.DictReader(open(p)):
            fi, li = resolve_pair(r)
            if fi is None or li is None:
                stats["unmatched"] += 1
                continue
            # span files (2023-26) and quarter files (2009-22) cover different years: merge both
            try:
                nfil = int(float(r.get("n_filings") or 1))
                if r.get("year") and r.get("quarter") and not r.get("first_year"):
                    qs = [(r["year"], r["quarter"])]
                else:
                    qs = _quarters_in_span(r["first_year"], r["first_q"], r["last_year"], r["last_q"])
            except Exception:
                continue
            share = max(1, nfil)
            for y, q in qs:
                months[(fi, li)][q_to_month(y, q)] += share
            stats["span_rows"] += 1
    for (fi, li), mos in months.items():
        total = sum(mos.values())
        rec_v = max(1, int(total))
        # add once with all months
        g.add_e(fi, li, 49, rec_v, 0, drawn=None)
        rec = g.E[(fi, li, 49)]
        rec["months"].update(mos)
        rec["span"] = None
        stats["edges"] += 1
    print("typ49", dict(stats), flush=True)
    return dict(stats)


def validate(g: Graph, extra: dict) -> dict:
    idx = {ident: i for ident, i in g.idx.items()}
    out = dict(extra)
    def usd_out(i, tys):
        by = collections.Counter()
        undated = 0.0
        for (s, t, ty), rec in g.E.items():
            if s != i or ty not in tys:
                continue
            if rec["months"]:
                for m, v in rec["months"].items():
                    y = 2009 + (m // 12)
                    by[y] += v
            else:
                undated += rec["v"]
        d = {str(k): v for k, v in sorted(by.items())}
        if undated:
            d["undated"] = undated
        return d

    if "R7070" in idx:
        b = usd_out(idx["R7070"], {50})
        out["ballard_ld2_by_year"] = b
        out["ballard_ld2_total"] = sum(b.values())
    if "L65360" in idx:
        out["brian_money_by_year"] = usd_out(idx["L65360"], {0, 3, 23})
    if "SC00835959" in idx:
        i = idx["SC00835959"]
        spent = sum(rec["v"] for (s, t, ty), rec in g.E.items() if s == i and ty in {20, 21, 22, 47, 48, 8, 4})
        recv = sum(rec["v"] for (s, t, ty), rec in g.E.items() if t == i and ty in {3, 23, 6})
        xfer = sum(rec["v"] for (s, t, ty), rec in g.E.items() if s == i and ty in {6})
        out["fairshake"] = dict(spent_ie=spent, received=recv, xfer_out=xfer)
    if "FEmbassy of the State of Qatar" in idx:
        i = idx["FEmbassy of the State of Qatar"]
        out["qatar"] = dict(
            money=sum(rec["v"] for (s, t, ty), rec in g.E.items() if (s == i or t == i) and ty in {0, 3, 4, 6, 8, 20, 21, 22, 23, 50}),
            fara_ties=sum(1 for (s, t, ty), rec in g.E.items() if (s == i or t == i) and ty == 17),
        )
    json.dump(out, open(OUT / "validation.json", "w"), indent=2)
    print("validation keys", list(out), flush=True)
    return out


def coverage_by_source(g: Graph) -> dict:
    """Per-source per-year $ or counts for the Page notes."""
    src = collections.defaultdict(lambda: collections.Counter())
    for (s, t, ty), rec in g.E.items():
        if rec["months"]:
            for m, v in rec["months"].items():
                y = 2009 + (m // 12)
                src[ty][y] += v
        else:
            src[ty]["undated"] += rec["v"] if ty in {0, 3, 23, 4, 46, 50, 21, 22} else 1
    labels = {
        0: "typ0_lobbyist_to_member",
        3: "typ3_lobbyist_to_pac",
        23: "typ23_lobbyist_to_superpac",
        4: "typ4_transfers",
        46: "typ46_spactrans",
        21: "typ21_ie_support",
        22: "typ22_ie_oppose",
        50: "typ50_firm_client_income",
        49: "typ49_roster",
        52: "typ52_committee_assignment",
        38: "typ38_wh_visitors",
        17: "typ17_fara",
    }
    out = {}
    for ty, lab in labels.items():
        out[lab] = {str(k): (round(v, 2) if isinstance(v, float) else v) for k, v in sorted(src[ty].items(), key=lambda x: str(x[0]))}
    (OUT / "coverage_by_source_year.json").write_text(json.dumps(out, indent=2) + "\n")
    return out


def main(argv: list[str]) -> None:
    g = Graph()
    g.load(V7)
    extra = {}
    extra["itcont"] = add_itcont(g)
    # optional LDA merge
    fcq_paths = [V6 / "firm_client_quarter.csv"]
    ros_paths = [V6 / "firm_roster_dated.csv"]
    for a in argv:
        p = Path(a)
        if "client_quarter" in p.name:
            fcq_paths.append(p)
        elif "roster" in p.name:
            ros_paths.append(p)
    ld_paths = []
    for a in argv:
        pth = Path(a)
        if "ld203" in pth.name or (pth.exists() and "edges_ld203" in pth.name):
            ld_paths.append(pth)
        elif "client_quarter" in pth.name:
            pass  # already in fcq_paths
        elif "roster" in pth.name:
            pass
    if ld_paths:
        extra["ld203"] = add_ld203(g, ld_paths)
    if any(p.exists() and p != V6 / "firm_client_quarter.csv" for p in fcq_paths):
        extra["typ50"] = add_typ50(g, fcq_paths)
        extra["typ49"] = add_typ49(g, ros_paths)
    meta = g.emit()
    extra["emit"] = meta
    extra["coverage"] = coverage_by_source(g)
    validate(g, extra)
    json.dump(extra, open(OUT / "build_stats.json", "w"), indent=2)
    print("done", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
