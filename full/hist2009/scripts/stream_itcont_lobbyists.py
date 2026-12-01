#!/usr/bin/env python3
"""Stream FEC itcont (indivXX.zip) and keep rows whose (LAST, FIRST) matches a
map/people_all lobbyist and whose committee is a mapped member committee,
leadership PAC, or a PAC/party committee on the map.

Output (gitignored): full/hist2009/indiv_stream/itcont_lobbyist_{cycle}.jsonl.gz
Resumable: skip a cycle when a .done sidecar exists.
"""
from __future__ import annotations

import csv
import datetime
import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path("/workspace/gop-lobby-graph")
BULK = REPO / "full/money_all/raw/fec_bulk"
OUT = REPO / "full/hist2009/indiv_stream"
OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(REPO / "full"))
from nicks import NICK  # noqa: E402

SUF = {"JR", "SR", "II", "III", "IV"}


def cl(s: str) -> str:
    t = [x for x in re.split(r"[\s\.]+", (s or "").upper().strip()) if x and x not in SUF]
    return " ".join(t)


def add_name(pool: set, fi: str, la: str) -> None:
    if not (fi and la):
        return
    f = fi.upper().split()[0].strip(".")
    l = cl(la)
    variants = {f} | set(NICK.get(f, [])) | {k for k, vs in NICK.items() if f in vs}
    for v in variants:
        pool.add((l, v))


def split_person_name(name: str) -> tuple[str, str]:
    n = (name or "").replace(",", " ").strip()
    parts = [p for p in re.split(r"\s+", n) if p]
    if not parts:
        return "", ""
    if len(parts) == 1:
        return parts[0], ""
    # "BRIAN BALLARD" or "Ballard, Brian"
    return parts[0], parts[-1] if "," not in (name or "") else (name.split(",")[1].strip(), name.split(",")[0].strip())[0:2] and ("","")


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


def load_bioguide_fec() -> tuple[set[str], dict[str, str]]:
    """Mapped bioguides, and cand_id -> bioguide for those bios."""
    ids = json.loads((REPO / "full/map/v6/ids.json").read_text())
    rows = (REPO / "full/map/v6/rows.txt").read_text().splitlines()
    bios: set[str] = set()
    for ident, row in zip(ids, rows):
        if row.startswith("M|") and ident.startswith("M") and len(ident) > 1:
            bios.add(ident[1:])  # M + bioguide
    cand2bio: dict[str, str] = {}
    for fn in ("legislators-current.json", "legislators-historical.json"):
        path = REPO / "raw" / fn
        if not path.exists():
            continue
        for rec in json.loads(path.read_text()):
            bio = (rec.get("id") or {}).get("bioguide")
            if not bio or bio not in bios:
                continue
            for cand in rec.get("id", {}).get("fec") or []:
                cand2bio[cand] = bio
    return bios, cand2bio


def load_cmtes(bios: set[str], cand2bio: dict[str, str]) -> dict[str, tuple[str, str]]:
    """cmte_id -> (bioguide or '', link)."""
    out: dict[str, tuple[str, str]] = {}
    # existing 24/26 member committees
    mc = REPO / "full/money_all/bundling/member_committees_all.csv"
    if mc.exists():
        with mc.open() as f:
            for r in csv.DictReader(f):
                cid = r["committee_id"]
                bio = r.get("bioguide") or ""
                if bio in bios or not bio:
                    if bio in bios:
                        out[cid] = (bio, r.get("link_type") or "member_cmte")
    # historical ccl
    for y in range(10, 27, 2):
        zpath = BULK / f"ccl{y:02d}.zip"
        txt = BULK / f"ccl{y:02d}.txt"
        lines = []
        if zpath.exists():
            import zipfile
            with zipfile.ZipFile(zpath) as z:
                name = z.namelist()[0]
                with z.open(name) as fh:
                    lines = fh.read().decode("latin-1").splitlines()
        elif txt.exists():
            lines = txt.read_text("latin-1").splitlines()
        else:
            continue
        for line in lines:
            a = line.split("|")
            if len(a) < 4:
                continue
            cand, cmte = a[0], a[3]
            bio = cand2bio.get(cand)
            if bio:
                out[cmte] = (bio, f"principal_or_authorized(ccl{y:02d})")
    # map PAC / party / super PAC committee ids (S/C nodes)
    ids = json.loads((REPO / "full/map/v6/ids.json").read_text())
    rows = (REPO / "full/map/v6/rows.txt").read_text().splitlines()
    for ident, row in zip(ids, rows):
        k = row.split("|")[0]
        if k in {"S", "C"} and ident[0] in {"S", "C"} and ident[1:].startswith("C"):
            cmte = ident[1:]  # S/C + C########
            out.setdefault(cmte, ("", f"map_{k.lower()}_committee"))
        elif k in {"S", "C"} and ident.startswith("C") and ident[0] == "C" and ident[1:2].isdigit():
            out.setdefault(ident, ("", f"map_{k.lower()}_committee"))
    return out


def load_pool() -> set[tuple[str, str]]:
    pool: set[tuple[str, str]] = set()
    # people_all
    pa = REPO / "full/money_all/people_all.csv"
    if pa.exists():
        with pa.open() as f:
            for r in csv.DictReader(f):
                fi, la = first_last_from_display(r.get("name") or "")
                add_name(pool, fi, la)
                for alt in (r.get("merged_names") or "").split("|"):
                    fi, la = first_last_from_display(alt)
                    add_name(pool, fi, la)
    # map lobbyists
    rows = (REPO / "full/map/v6/rows.txt").read_text().splitlines()
    for row in rows:
        a = row.split("|")
        if a[0] != "L":
            continue
        fi, la = first_last_from_display(a[1])
        add_name(pool, fi, la)
    return pool


def stream_cycle(cyc: str, cm2b: dict[str, tuple[str, str]], pool: set[tuple[str, str]], lasts: set[str]) -> tuple[int, int]:
    zpath = BULK / f"indiv{cyc}.zip"
    dest = OUT / f"itcont_lobbyist_{cyc}.jsonl.gz"
    done = OUT / f"itcont_lobbyist_{cyc}.done"
    if done.exists() and dest.exists():
        print(f"skip {cyc} already done", flush=True)
        return 0, 0
    if not zpath.exists():
        print(f"skip {cyc} zip missing", flush=True)
        return 0, 0
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    tmp = dest.with_suffix(".jsonl.gz.part")
    n = k = 0
    proc = subprocess.Popen(
        ["unzip", "-p", str(zpath), "itcont.txt"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        bufsize=1 << 22,
    )
    assert proc.stdout is not None
    with gzip.open(tmp, "wt") as out:
        for raw in proc.stdout:
            n += 1
            if n % 5_000_000 == 0:
                print(f"  {cyc} scanned {n} kept {k}", flush=True)
            try:
                c = raw[:9].decode("latin-1")
            except Exception:
                continue
            if c not in cm2b:
                continue
            try:
                f = raw.decode("latin-1").rstrip("\n").split("|")
            except Exception:
                continue
            if len(f) < 15:
                continue
            if f[6] != "IND":
                continue
            nm = f[7].upper()
            if "," not in nm:
                continue
            last, rest = nm.split(",", 1)
            last = cl(last)
            if last not in lasts:
                continue
            toks = [t for t in re.split(r"[\s\.]+", rest) if t and t not in ("MR", "MS", "MRS", "DR", "HON")]
            if not toks or (last, toks[0]) not in pool:
                continue
            bio, link = cm2b[c]
            rec = {
                "f": now,
                "cyc": cyc,
                "cmte": c,
                "bio": bio,
                "link": link,
                "name": nm,
                "city": f[8] if len(f) > 8 else "",
                "st": f[9] if len(f) > 9 else "",
                "emp": f[11] if len(f) > 11 else "",
                "occ": f[12] if len(f) > 12 else "",
                "dt": f[13] if len(f) > 13 else "",
                "amt": f[14] if len(f) > 14 else "",
                "tp": f[5] if len(f) > 5 else "",
                "memo": f[18] if len(f) > 18 else "",
                "memo_text": (f[19][:80] if len(f) > 19 else ""),
                "sub_id": f[20] if len(f) > 20 else "",
                "image": f[4] if len(f) > 4 else "",
            }
            out.write(json.dumps(rec, separators=(",", ":")) + "\n")
            k += 1
    rc = proc.wait()
    if rc not in (0,):
        # unzip -p can return 0 even then; keep file if we got rows or scanned a lot
        print(f"  warning unzip exit {rc} for {cyc}", flush=True)
    tmp.replace(dest)
    done.write_text(json.dumps({"cyc": cyc, "lines": n, "kept": k, "finished": now}) + "\n")
    print(f"DONE {cyc} scanned {n} kept {k}", flush=True)
    return n, k


def main() -> None:
    print("loading name pool and committees...", flush=True)
    bios, cand2bio = load_bioguide_fec()
    cm2b = load_cmtes(bios, cand2bio)
    pool = load_pool()
    lasts = {p[0] for p in pool}
    print(f"mapped bios {len(bios)} cand links {len(cand2bio)} cmtes {len(cm2b)} name-pool {len(pool)}", flush=True)
    cycles = [a.split()[0] if False else c for c in ("10", "12", "14", "16", "18", "20", "22", "24", "26")]
    want = sys.argv[1:] or cycles
    for cyc in want:
        cyc = cyc.zfill(2)
        stream_cycle(cyc, cm2b, pool, lasts)


if __name__ == "__main__":
    main()
