function NetworkSvg(props: { view: View; setView: (v: View) => void; edges: Ed[]; shown: number[]; sels: number[]; lit: Set<number>; hi: (e: Ed) => boolean; owner: Map<number, number[]>; onSelect: (i: number | null, add: boolean) => void; by: string; theme: Theme }) {
  const { view, setView, edges, shown, sels, lit, hi, owner, onSelect, by, theme } = props;
