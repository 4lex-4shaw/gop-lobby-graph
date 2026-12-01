const PARTY_COL: Record<string, string> = { R: "#D62728", D: "#1F77B4", I: "#9467BD", M: "#7F7F7F", U: "#A3A3A3" };
const FAM_COL = ["#2CA02C", "#FF7F0E", "#E377C2", "#17BECF", "#BCBD22", "#6B6ECF", "#E7BA52", "#8C564B", "#A55194"];
const KFAM: Record<string, number> = { C: 0, B: 0, K: 1, F: 3, R: 3, S: 4, N: 4, H: 5, W: 5, U: 5, A: 6 };
const ncol = (n: Nd): string => n.k === "L" || n.k === "M" ? PARTY_COL[n.p] || PARTY_COL.U : FAM_COL[n.k === "N" && n.sub === "Travel sponsor" ? 7 : KFAM[n.k] !== undefined ? KFAM[n.k] : 8];
const LEG: [number, [string, string][]][] = [[0, [["d", "PAC or party committee"], ["d", "Bundler"]]], [1, [["t", "Client or company"]]], [2, []], [3, [["d", "Foreign principal"], ["d", "FARA registrant"]]], [4, [["d", "Super PAC or IE spender"], ["d", "Nonprofit or 527"]]], [5, [["d", "Committee"], ["v", "Bill"], ["h", "Caucus"]]], [6, [["d", "Agency"]]], [7, [["d", "Travel sponsor"]]], [8, []]];
