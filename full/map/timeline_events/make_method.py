#!/usr/bin/env python3
"""Write <outdir>/tl_method.json: the definition and caveat bullets shown under the policy timeline.
usage: make_method.py <outdir>  (reads pack_stats.json and tl_stats.json there)"""
import json,sys,os
o=sys.argv[1]
ps=json.load(open(f'{o}/pack_stats.json'))
et=ps['events_by_type']
minb=ps['min_bill_lines']; bn=ps.get('broad_n'); bm=ps.get('broad_min')
broad=f" Bills that more than {bn} entities cited need at least {bm} lines from the entity." if bn and bm else ""
M=[
 f"Events on file: {et.get('L',0):,} bills, {et.get('E',0):,} executive actions and {et.get('P',0):,} Trump posts, linked to {ps['entities']:,} entities ({ps['links']:,} entity–event links), plus industry-level matches for {ps['profiles']:,} entities that have LD-2 issue profiles. Built {ps.get('built','')}.",
 "High relevance means one of five things. (1) Named: the Federal Register title or summary of a presidential document names the entity (for company-specific orders, the full text), or a Trump post made while in office names it and was reviewed by hand as being about the entity (posts that only mention a company in passing, endorsements and stock remarks were dropped). (2) Lobbied bill: the entity's own LD-2 reports listed the bill number in at least "+str(minb)+" activity lines, with the first listing in or before the quarter of the milestone, and the bill became law, was vetoed, or (119th Congress only) passed the House or Senate."+broad+" (3) Country: for foreign principals, an executive action aimed at the principal's country (tariffs and sanctions count as unfavorable; agreements, lifted sanctions and exemptions as favorable). (4) Curated: an event from the second-term Trump timeline (MRB-11) matched to the entity. (5) Industry: a presidential action or landmark law that a written rule ties to one of the entity's main LD-2 issue codes (each code is at least 15% of its LD-2 activity lines; at most four codes). Industry matches apply only to companies and lobbying firms, not to nonprofits, unions or political groups, and not through advocacy codes such as environment, clean air and water, labor, immigration, education, firearms or government issues.",
 "Direction is from the entity's point of view. Bill links are always Neutral or undetermined, because LD-2 reports say a client lobbied on a bill, not for or against it. Named and curated events were assessed by hand from the document title and text (Medium confidence). Industry matches use the rule's stated direction for that industry, e.g. crypto-friendly orders are favorable to financial-services and crypto lobbying clients (Low confidence). Trump-post direction was assessed by hand from the post text (Medium confidence).",
 "Payments are the map's dated money ties inside the selected window: for clients, what they paid lobbying firms (LD-2 income by quarter) or gave as contributions; for firms, the LD-2 income they reported from each client, and their clients' events are shown with the client named; for PACs, committees and donors, their dated contributions. Quarterly and yearly amounts are spread evenly over the months they cover.",
 "Paid in prior N months adds the payments from the same entity (or, for an event that came via a client, between the firm and that client) in the event's month and the N months before it. The summary counts favorable events that had such a payment and adds up the dollars in those windows, counting each month once. Lobbying is continuous for many clients, so most favorable events will have a prior payment; compare with the unfavorable count before reading anything into it.",
 "This is a timeline of public records, not a finding that any payment caused any outcome. Company names were matched to documents by exact phrase with a reviewed exclusion list; some matches will still be wrong and some real links missed.",
 "Sources: Federal Register presidential documents 2009–2026 (federalregister.gov API); bill status for the 111th–119th Congresses (GovInfo BILLSTATUS bulk data); Trump's X/Twitter archive 2009–2021 (CompleteTrumpTweetsArchive) and Truth Social posts 2022 to Dec 7, 2026 (Truth Social archive and trumpstruth.org); LD-2 reports 2009–2026 (Senate and House LDA); the MRB-11 second-term timeline. Every event links to its source.",
]
pm=ps.get('profmin') or 0
tl=ps.get('title_limits',{})
cut=[f"Left out to fit the page's size limit: bill links where the entity's LD-2 reports named the bill in fewer than {minb} activity lines"+(f" (fewer than {bm} for bills more than {bn} entities cited)" if bn and bm else '')]
if pm: cut.append(f"industry-level matches for entities with less than ${pm:,.0f} in dated money ties on the map")
cut.append(f"titles are cut to {tl.get('L')} characters for bills, {tl.get('E')} for executive actions and {tl.get('P')} for posts (the source link has the full text)")
M.append('; '.join(cut)+'.')
extra=os.environ.get('TL_DROPPED')
if extra: M.append(extra)
json.dump(M,open(f'{o}/tl_method.json','w'),ensure_ascii=False,indent=1)
print(len(json.dumps(M)))
