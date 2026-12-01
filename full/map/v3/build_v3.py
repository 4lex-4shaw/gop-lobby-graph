import json
P='parts/'
r=lambda f: open(P+f).read()
s=open('live.tsx').read()
L=s.split('\n')
def rep(old,new,count=1):
    global s
    assert s.count(old)==count, (old[:80], s.count(old))
    s=s.replace(old,new)
d=json.load(open('map_v3_indexed.json'))
ixe=d['ixe'].split(' ')
n=len(ixe); ch=[ixe[:n//3], ixe[n//3:2*n//3], ixe[2*n//3:]]
data='\nconst IXP = "%s";\n'%d['ixp'] + ''.join('const IXE%d = "%s";\n'%(i,' '.join(c)) for i,c in enumerate(ch)) + 'const IXE = [IXE0, IXE1, IXE2].join(" ");'
rep('const ESB = [EB0, EB1, EB2, EB3, EB4].join(" ");', 'const ESB = [EB0, EB1, EB2, EB3, EB4].join(" ");'+data)
rep('sc: number; m: number[]; d: boolean };', 'sc: number; m: number[]; d: boolean; px: boolean };')
rep('''d: a[4] !== "" }; });
const EDGES: Ed[] = [ESA, ESB].join(" ").split(" ").filter((t: string) => t.length > 0).map((t: string) => { const a = t.split("."); return { s: parseInt(a[0], 36), t: parseInt(a[1], 36), ty: parseInt(a[2], 36), v: parseInt(a[3], 36), c: a[4] ? Number(a[4]) : 0 }; }).filter((e: Ed) => e.s < NODES.length && e.t < NODES.length);''',
'''d: a[4] !== "", px: a[4] !== "" }; });
IXP.split(" ").filter((t: string) => t.length > 0).forEach((t: string) => { const a = t.split("."); const n = NODES[parseInt(a[0], 36)]; if (n && !n.d) { n.x = parseInt(a[1], 36); n.y = parseInt(a[2], 36); n.px = true; } });
const parseEdges = (src: string): Ed[] => src.split(" ").filter((t: string) => t.length > 0).map((t: string) => { const a = t.split("."); return { s: parseInt(a[0], 36), t: parseInt(a[1], 36), ty: parseInt(a[2], 36), v: parseInt(a[3], 36), c: a[4] ? Number(a[4]) : 0 }; }).filter((e: Ed) => e.s < NODES.length && e.t < NODES.length);
const EDGES: Ed[] = parseEdges([ESA, ESB].join(" "));
const XEDGES: Ed[] = parseEdges(IXE);
const ALLE: Ed[] = EDGES.concat(XEDGES);''')
lean=[l for l in L if l.startswith('const LEAN:')][0]
rep(lean, lean+'\n'+r('top.tsx').rstrip('\n'))
# NetworkSvg signature
i=L.index([l for l in L if l.startswith('function NetworkSvg(')][0])
rep(L[i]+'\n'+L[i+1]+'\n', r('svg.tsx'))
a=s.index('  const z = view.w / 1000;\n'); b=s.index('  return (\n', a)
s=s[:a]+r('svgmid.tsx')+s[b:]
a=s.index('      <rect x={-2000}'); b=s.index('    </svg>\n', a)
s=s[:a]+r('svgrect.tsx')+s[b:]
# App head
a=s.index('  const dv = theme.dataviz;\n'); b=s.index('  const [famOn, setFamOn]', a)
s=s[:a]+s[b:]
rep('  const [sel, setSel] = useState<number | null>(null);\n', '  const [sels, setSels] = useState<number[]>([]);\n  const [hl, setHl] = useState<string>("all");\n')
a=s.index('  const cl = Number(conf);\n'); b=s.index('  const lKey = ', a)
s=s[:a]+r('logic.tsx')+'\n'+s[b:]
rep('''shape === "t" ? <polygon points="6,0 12,11 0,11" fill={c} /> :''', '''shape === "t" ? <polygon points="6,0 12,11 0,11" fill={c} /> : shape === "v" ? <polygon points="6,12 12,1 0,1" fill={c} /> : shape === "h" ? <polygon points="12,6 9,11.2 3,11.2 0,6 3,0.8 9,0.8" fill={c} /> :''')
rep('"https://github.com/413x45h4w/gop-lobby-graph"', '"https://github.com/4lex-4shaw/gop-lobby-graph"')
rep('onClick={() => { setView(FULL); setSel(null); }}', 'onClick={() => { setView(FULL); setSels([]); }}')
ml=[l for l in s.split('\n') if l.startswith('        {matches.length > 0 ?')][0]
rep(ml+'\n', r('ui_matches.tsx'))
rep('{swatch(fcol(j), "", "l")}', '{swatch(FAM_COL[j], "", "l")}')
a=s.index('        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 16px" }}>\n          {swatch(pcol("R")'); b=s.index('        <NetworkSvg', a)
s=s[:a]+r('ui_legend.tsx')+s[b:]
rep('edges={visEdges} shown={shown} sel={sel} nbrs={nbrs} onSelect={(i: number | null) => setSel(i)} ncol={ncol} fcol={fcol} by={by}', 'edges={drawEdges} shown={shown} sels={sels} lit={lit} hi={hiE} owner={owner} onSelect={pick} by={by}')
rep('Edge colour is the layer family; solid lines', 'Ties and entities share one colour per layer family, and people are filled by party; solid lines')
rep('Click a node for its sphere, drag to pan,', 'Click a node for its sphere; shift, Ctrl or ⌘ + click adds or removes it from a multiple selection (or switch on several search results). Selected entities get a solid ring and a number, neighbours carry the numbers of the selections they tie to, and neighbours shared by two or more selections get a dashed ring and ◆. Drag to pan,')
rep('{selN.d ? null : <Callout lead="Indexed only">This entity is not drawn on the map. The totals below come from the full dataset.</Callout>}',
    '{selN.d ? null : <Callout lead="Indexed only">{selN.px ? "This entity is not part of the default map. While it is selected it is drawn beside its neighbours with its capped ties; the totals below come from the full dataset." : "This entity is not drawn and has no ties in the map data. The totals below come from the full dataset."}</Callout>}')
a=s.index('            <Text>Drawn ties are capped per entity'); b=s.index('        ) : null}\n',a)+len('        ) : null}\n')
s=s[:b]+r('ui_multi.tsx')+s[b:]
rep('caption="Indexed entities can be searched and opened in the sphere panel, with full totals, but are not drawn."', 'caption={`Indexed entities can be searched and opened in the sphere panel with full totals. ${nPlaced} of the ${nIdx} indexed entities have ties in the map data (capped at 6 per tie type) and are drawn beside their neighbours while selected; the other ${nIdx - nPlaced} have none.`}')
open('v3.tsx','w').write(s)
print(len(s), s.count('pcol'), s.count('fcol'), s.count('setSel('), s.count(' sel '))
