#!/usr/bin/env python3
"""Splice v7 graph data into the published v5.tsx Page source."""
import json, re, textwrap
from pathlib import Path

SRC = Path("/workspace/mapbuild/v5/v5.tsx")
OUT = Path("/workspace/mapbuild/v5/v5.tsx")
V7 = Path("/workspace/gop-lobby-graph/full/map/v7")
COV_IE = Path("/workspace/gop-lobby-graph/full/outside_money/cov_page_rows.json")
COV_MONEY = Path("/workspace/gop-lobby-graph/full/outside_money/cov_money_page_rows.json")

CHUNK = 72_000  # chars per literal, below prior ~80KB chunks


def chunk_tokens(tokens, sep=" ", budget=CHUNK):
    packs, cur = [], []
    n = 0
    for tok in tokens:
        add = len(tok) + (1 if cur else 0)
        if cur and n + add > budget:
            packs.append(sep.join(cur))
            cur, n = [tok], len(tok)
        else:
            cur.append(tok)
            n += add
    if cur:
        packs.append(sep.join(cur))
    return packs


def chunk_lines(lines, budget=CHUNK):
    packs, cur = [], []
    n = 0
    for line in lines:
        add = len(line) + (1 if cur else 0)
        if cur and n + add > budget:
            packs.append("\n".join(cur))
            cur, n = [line], len(line)
        else:
            cur.append(line)
            n += add
    if cur:
        packs.append("\n".join(cur))
    return packs


def js_dq(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def js_bt(s: str) -> str:
    return "`" + s.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${") + "`"


def arr_const(name, body):
    # one double-quoted string in an array, matching v5 style
    return f"const {name} = [\n{js_dq(body)}\n];\n"


def str_const(name, body):
    return f"const {name} = {js_dq(body)};\n"


def bt_const(name, body):
    return f"const {name} = {js_bt(chr(10) + body if not body.startswith(chr(10)) else body)};\n"


def names(prefix, n, style="num"):
    if style == "letters":
        # RSA, RSB, ... RSZ, RS0, RS1...
        out = []
        for i in range(n):
            if i < 26:
                out.append(f"{prefix}{chr(65 + i)}")
            else:
                out.append(f"{prefix}{i}")
        return out
    return [f"{prefix}{i}" for i in range(n)]


def js_list(vals):
    return "[" + ", ".join(vals) + "]"


def main():
    src = SRC.read_text()
    rows = (V7 / "rows.txt").read_text().splitlines()
    es = (V7 / "es.txt").read_text().split()
    ixe = (V7 / "ixe.txt").read_text().split()
    dt = (V7 / "dt.txt").read_text().split()
    lay = (V7 / "lay.txt").read_text().strip()

    rs_packs = chunk_lines(rows)
    # split drawn edges ~half into EA / EB like before
    mid = max(1, len(es) // 2)
    ea_packs = chunk_tokens(es[:mid])
    eb_packs = chunk_tokens(es[mid:]) or [""]
    ixe_packs = chunk_tokens(ixe)
    dt_packs = chunk_tokens(dt)

    rs_names = names("RS", len(rs_packs), "letters")
    ea_names = names("EA", len(ea_packs), "num")
    eb_names = names("EB", len(eb_packs), "num")
    ixe_names = names("IXE", len(ixe_packs), "num")
    dt_names = names("DT", len(dt_packs), "num")

    parts = []
    for n, body in zip(rs_names, rs_packs):
        parts.append(bt_const(n, body))
    for n, body in zip(ea_names, ea_packs):
        parts.append(arr_const(n, body))
    for n, body in zip(eb_names, eb_packs):
        parts.append(arr_const(n, body))
    parts.append(f"const ESA = {js_list(ea_names)}.join(\" \");\n")
    parts.append(f"const ESB = {js_list(eb_names)}.join(\" \");\n")
    parts.append(str_const("LAY", lay))
    for n, body in zip(dt_names, dt_packs):
        parts.append(str_const(n, body))
    parts.append("const BUB: Record<string, number[]> = { D: [240, 350, 197, 276], R: [760, 350, 200, 280], X: [500, 350, 55, 300] };\n")
    for n, body in zip(ixe_names, ixe_packs):
        parts.append(arr_const(n, body))
    parts.append(f"const IXE = {js_list(ixe_names)}.join(\" \");\n")
    data_block = "\n".join(parts)

    # Replace from const RSA through const IXE = ...;
    m = re.search(r"^const RSA =", src, re.M)
    m2 = re.search(r"^const IXE = .*;\n", src, re.M)
    if not m or not m2:
        raise SystemExit("could not find RSA/IXE bounds")
    src = src[: m.start()] + data_block + "\n" + src[m2.end() :]

    # RS join
    src = re.sub(
        r"const RS = \[[^\]]+\]\.join\(\"\\n\"\)",
        lambda m: "const RS = " + js_list(rs_names) + ".join(\"\\n\")",
        src,
        count=1,
    )

    # DATED packs
    src = re.sub(
        r"\[DT0, DT1, DT2, DT3, DT4\]\.join\(\" \"\)",
        f"{js_list(dt_names)}.join(\" \")",
        src,
        count=1,
    )

    # typ 52
    if "Committee assignment|" not in src:
        src = src.replace(
            '"Firm → PAC|0|$"].map((s: string) => s.split("|"));',
            '"Firm → PAC|0|$", "Committee assignment|5|"].map((s: string) => s.split("|"));',
        )

    # COV constants
    cov = json.loads(COV_IE.read_text())
    cov_m = json.loads(COV_MONEY.read_text())

    def emit_cov(name, rows):
        lines = [f"const {name}: string[][] = ["]
        for r in rows:
            inner = ", ".join(js_dq(str(x)) for x in r)
            lines.append(f"[{inner}],")
        lines.append("];")
        return "\n".join(lines)

    new_cov = emit_cov("COV", cov) + "\n" + emit_cov("COV_MONEY", cov_m)
    src = re.sub(
        r"const COV: string\[\]\[\] = \[.*?\];",
        new_cov,
        src,
        count=1,
        flags=re.S,
    )

    # Coverage prose: replace the outdated "still 2023–2026" paragraph
    old_para = (
        "The previous map kept only the top 5 IE targets per spender and only current members, "
        "which is why Fairshake's page omitted Gallego (the IE was filed by Protect Progress) and omitted "
        "Katie Porter and Sherrod Brown (former members). Those limits are gone. Party-committee transfer "
        "volume is still limited to transfers that land on another committee already on the map. X and Instagram "
        "remain recent-only. Other layers (LDA, FEC individual gifts, travel, White House logs) are still 2023–2026 "
        "in this revision; a 2009 backfill of those layers is in progress."
    )
    new_para = (
        "The previous map kept only the top 5 IE targets per spender and only current members, "
        "which is why Fairshake's page omitted Gallego (the IE was filed by Protect Progress) and omitted "
        "Katie Porter and Sherrod Brown (former members). Those limits are gone, including the old top-N caps "
        "on lobbyist contributions, firm→client LD-2 income, and committee-to-member gifts. This revision adds "
        "uncapped firm→client LD-2 income for 2023–26 as indexed client nodes, contribution ties for every map "
        "lobbyist who already has 2023–26 FEC, PAC or LD-203 rows (Brian Ballard included), committee assignment "
        "ties from the 110th–119th Congresses, committee→member contributions and PAC transfers from the 2010–2022 "
        "FEC files, and Obama-era White House visitor-log name matches (with the existing Biden-era matches). "
        "LD-1/LD-2/LD-203 filings from 2009 onward and individual contributions (itcont) from 2010–2022 are still "
        "being collected and are not on this revision. Trump-era White House logs remain unpublished. House travel "
        "records for 2009–2017 were not available at the Clerk's published zip URL. X and Instagram remain recent-only. "
        "Party-committee transfer volume is still limited to transfers that land on another committee already on the map. "
        "Itemized receipts from mapped lobbyists will not match a PAC's full FEC summary; see the receipts table below."
    )
    if old_para in src:
        src = src.replace(old_para, new_para)
    else:
        print("WARN: coverage paragraph not found verbatim")

    # Insert money-entity table after the IE table
    ie_table = (
        '<Table columns={["Committee", "Cycle", "FEC IE total", "Our total through FEC coverage date", "Coverage", "After that date", "Candidates", "Members"]} '
        'align={["start", "start", "end", "end", "end", "end", "end", "end"]} rows={COV} />'
    )
    money_table = (
        ie_table
        + '\n        <Text>The table above compares our independent expenditures with the FEC PAC summary (webk) only through each summary\'s coverage date, by the two-year cycle of the expenditure date. "After that date" amounts stay on the map. Fairshake is 100.0% in 2024 and 98.9% in 2026; its affiliates Defend American Jobs and Protect Progress remain at or above 99.8% through their coverage dates. The National Association of Realtors Congressional Fund is 100.0% in every cycle from 2010 through 2024. Senate Leadership Fund stays near 0% on its own committee id because almost all of its IEs are filed under affiliates.</Text>\n'
        + '        <Text>The next table is a money-entity coverage audit of receipts and disbursements versus the same PAC summary. "Our itemized received" counts only contributions and transfers that land on a mapped endpoint (lobbyists, clients, and committees already in the graph), so the share of webk receipts is a coverage rate, not an error rate. Independent expenditures in that table are this committee\'s own Schedule E (not IEs filed via affiliates). The Realtors\' traditional PAC (C00030718) is not a node on the map; its FEC summary totals are included for the NAR-by-cycle check.</Text>\n'
        + '        <Table columns={["Committee", "Cycle", "FEC receipts", "Our itemized received", "Receipt coverage", "FEC disbursements", "Our own IEs", "Transfers out"]} '
        + 'align={["start", "start", "end", "end", "end", "end", "end", "end"]} rows={COV_MONEY} />'
    )
    if ie_table in src:
        src = src.replace(ie_table, money_table)
    else:
        print("WARN: IE table not found")

    # Drawn vs indexed caption still says "capped at 6 per tie type"
    src = src.replace(
        "the other ${nIdx - nPlaced} have none.`}",
        "the other ${nIdx - nPlaced} have none. Contribution, firm→client and committee-assignment ties are no longer top-N capped.`}",
    )

    OUT.write_text(src)
    print("wrote", OUT, "bytes", OUT.stat().st_size)
    print("chunks RS", len(rs_packs), "EA", len(ea_packs), "EB", len(eb_packs),
          "IXE", len(ixe_packs), "DT", len(dt_packs))
    print("nodes", len(rows), "E", len(es), "X", len(ixe), "DT", len(dt))
    print("COV", len(cov), "COV_MONEY", len(cov_m))


if __name__ == "__main__":
    main()
