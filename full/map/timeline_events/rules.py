"""Explicit, documented rules that tag presidential documents (and curated actions/posts) with the LDA general issue codes
(industries) they target and the direction for that industry. Applied to the title (+ FR abstract). First matching rule per
group wins; several groups can match one document. Direction: '+' favorable, '-' unfavorable, '0' mixed/undetermined.
Each rule: (id, regex, president filter or None, {code: dir}, rationale). Confidence for industry-tier links is 'low' unless the
rule is marked 'm' (the title names the industry and the action unambiguously)."""
import re
T1='Trump'; B='Biden'; O='Obama'
RULES=[
# --- digital assets / crypto
('crypto_t',r'digital (asset|financial technolog)|cryptocurrenc|bitcoin|stablecoin|\bcrypto\b|crypto\.com',T1,{'FIN':'+','BAN':'+'},'Trump action promoting digital assets/crypto (reserve, 401(k) access, ending "regulation by enforcement")','m'),
('crypto_b',r'digital assets',B,{'FIN':'0','BAN':'0'},'Biden digital-asset EO orders studies and oversight (mixed for crypto)',''),
('alt401k',r'alternative assets|401\(k\)',T1,{'FIN':'+','RET':'+'},'Opens 401(k) plans to private equity/crypto/alternative assets','m'),
('debank',r'fair banking|debank',T1,{'BAN':'-','FIR':'+','FIN':'+'},'Bars "politicized debanking": new constraints on banks; favorable to crypto and firearms firms that said they were debanked',''),
# --- energy
('energy_t',r'energy (emergency|dominance)|unleashing american energy|\bcoal\b|offshore (energy|oil|drilling|leas)|\boil\b|natural gas|pipeline|keystone|\blng\b|drilling|nuclear (energy|reactor|power|fuel|industrial)|grid reliab|critical mineral|\bmining\b|seabed|uranium|alaska.{0,30}(resource|potential)',T1,{'FUE':'+','ENG':'+','NAT':'+','UTI':'+'},'Trump action expanding fossil/nuclear/mineral supply or easing permitting','m'),
('energy_wind_t',r'offshore wind|wind (energy|leasing|turbine|project)|green new deal|electric vehicle mandate|\bev mandate',T1,{'ENG':'0','FUE':'+','AUT':'+'},'Trump action against wind/EV mandates: favorable to fossil fuels and automakers, unfavorable to renewables',''),
('climate_b',r'climate crisis|tackling the climate|clean energy|methane|carbon pollution|environmental justice|pause.{0,20}(oil|gas|lease)',B,{'FUE':'-','ENG':'0','ENV':'+','CAW':'+'},'Biden climate/clean-energy action: restrictive for fossil fuels',''),
('climate_o',r'climate change|clean (energy|power)|carbon pollution|power sector carbon|arctic|offshore drilling|keystone',O,{'FUE':'-','ENG':'0','ENV':'+','CAW':'+'},'Obama climate/energy action: restrictive for fossil fuels',''),
('kxl_b',r'keystone',B,{'FUE':'-'},'Revokes Keystone XL permit','m'),
# --- pharma / health
('mfn',r'most.favored.nation|drug pric|prescription drug (cost|pric)|lowering (prescription )?drug|trumprx|insulin pric|epipen',None,{'PHA':'-','HCR':'0','MMM':'0'},'Drug-price action (MFN pricing, price caps, importation) lowers manufacturer prices','m'),
('pharma_dom',r'(domestic|american).{0,40}(pharmaceutical|medicine|drug).{0,40}(production|manufactur)|critical medicines|essential medicines',None,{'PHA':'+'},'Regulatory relief / incentives for domestic drug manufacturing',''),
('pharma_232',r'(232|import|tariff).{0,60}pharmaceutical|pharmaceutical.{0,60}(import|tariff)',T1,{'PHA':'-'},'Tariff on imported pharmaceuticals / ingredients',''),
('pricetrans',r'price transparency',None,{'HCR':'-','INS':'-'},'Price-transparency mandate on hospitals and insurers',''),
('aca_t',r'affordable care act|obamacare|healthcare choice|association health|short-term',T1,{'INS':'0','HCR':'0'},'Trump action loosening ACA rules (mixed for insurers/providers)',''),
('aca_b',r'affordable care act|access to health|medicaid',B,{'INS':'0','HCR':'+'},'Biden action expanding ACA/Medicaid coverage',''),
('ivf',r'\bivf\b|fertility',T1,{'HCR':'+','PHA':'+'},'Expands IVF access / pricing',''),
('mahas',r'make america healthy|food dyes|ultra-processed',T1,{'FOO':'-','BEV':'-'},'MAHA action targeting food additives and processed food',''),
# --- tech / AI / telecom
('ai_t',r'artificial intelligence|\bai\b|data center|semiconductor|\bchips\b|quantum|\b5g\b|broadband|spectrum|wireless',T1,{'CPI':'+','SCI':'+','TEC':'+'},'Trump action easing rules for / promoting AI, data centers, chips, spectrum','m'),
('ai_b',r'artificial intelligence|semiconductor|chips|broadband|competition in the american economy',B,{'CPI':'0','SCI':'0','TEC':'0'},'Biden tech action (AI safety rules, competition policy): mixed for tech',''),
('ai_o',r'broadband|spectrum|cybersecurity|artificial intelligence|computing',O,{'CPI':'0','TEC':'+'},'Obama tech/broadband action',''),
('china_apps',r'tiktok|bytedance|wechat|tencent|huawei|alipay|chinese.{0,30}(software|application|military compan)|communist chinese military',None,{'TEC':'0','CPI':'0'},'Restrictions on Chinese tech firms (unfavorable to the named firms)',''),
('ict_supply',r'information and communications technology|telecommunications (services|supply chain)',None,{'TEC':'-','CPI':'-'},'New restrictions on ICT supply chain transactions',''),
('h1b',r'h-1b|specialty occupation|foreign workers|immigrant workers|labor market.{0,30}immigra',T1,{'IMM':'-','CPI':'-'},'Restricts or adds fees to skilled-worker visas used by tech firms','m'),
('social_censor',r'online censorship|social media|online platform',T1,{'TEC':'-','CPI':'-'},'Targets platform moderation (Section 230 review)',''),
# --- finance
('finreg_t',r'core principles for regulating|financial (regulat|system)|fiduciary|consumer financial|community bank|capital requirements|private equity|retirement',T1,{'FIN':'+','BAN':'+'},'Trump deregulatory finance action','m'),
('finreg_o',r'financial (regulat|system)|consumer financial|fiduciary|retirement security',O,{'FIN':'-','BAN':'-'},'Obama financial-regulation action (tighter rules)',''),
('housing',r'housing|homeownership|mortgage|fannie|freddie|institutional investor',None,{'HOU':'0','RES':'0','BAN':'0'},'Housing-finance action (mixed by segment)',''),
('student',r'accreditation|free inquiry|foreign (gifts|funding|influence).{0,40}(universit|college)|department of education|admissions|campus',T1,{'EDU':'-'},'Trump higher-education action (accreditation, ED downsizing, campus conditions): restrictive for colleges',''),
('hbcu',r'historically black colleges|student loan (debt|payment relief)|discharging.{0,40}student loan',None,{'EDU':'+'},'Support for HBCUs or student-loan relief',''),
('student_b',r'student (loan|debt)|higher education',B,{'EDU':'+'},'Biden student-debt relief / higher-ed support',''),
# --- defense / aerospace / maritime / transport
('defense',r'defense industrial|shipbuild|munitions|\bdrones?\b|unmanned aircraft|golden dome|missile defense|department of war|defense acquisition|arms transfer|foreign military sales',T1,{'DEF':'+','AER':'+','MAR':'+'},'Trump action expanding defense procurement / exports','m'),
('defense_buyback',r'defense contractor.{0,40}(buyback|dividend|executive pay)|stock buyback',T1,{'DEF':'-'},'Limits on defense contractors buybacks/pay',''),
('space',r'commercial space|space (exploration|industry|council|commerce|traffic)|commercial use of space|supersonic|air traffic|aviation|flying car|evtol',T1,{'AER':'+','AVI':'+'},'Trump action easing rules for commercial space / aviation','m'),
('maritime',r'\bmaritime\b|shipbuild|jones act|\bports?\b|\bshipping\b|seafood',T1,{'MAR':'+'},'Trump maritime / shipbuilding support',''),
('autos_t',r'automobile|automotive|auto parts|vehicle',T1,{'AUT':'0'},'Trump auto-sector action (tariff/rules; mixed for automakers)',''),
('autos_o',r'automobile|fuel economy|vehicle',O,{'AUT':'0'},'Obama auto action',''),
# --- agriculture / food
('ag_t',r'agricultur|\bfarm(er|ers|ing)?\b|rural prosperity|\bbeef\b|food supply|fertilizer|biofuel|ethanol|\bcrops?\b|cattle|seafood',T1,{'AGR':'+','FOO':'0'},'Trump action aiding farmers / rural producers or adjusting ag tariffs','m'),
('ag_o',r'agricultur|\bfarm(er|ers|ing)?\b|rural (council|economic|america)|biofuel|food safety',O,{'AGR':'+'},'Obama agricultural/rural action',''),
# --- labor
('labor_t',r'collective bargaining|labor-management|federal union|project labor|apprentice|federal employee|schedule f|civil service',T1,{'LBR':'-','GOV':'0'},'Trump action curbing federal unions / civil-service protections','m'),
('labor_d',r'project labor agreement|minimum wage|worker organizing|labor-management forums|fair pay|collective bargaining rights',None,{'LBR':'+'},'Democratic-administration action expanding labor protections / PLAs',''),
# --- firearms
('bump',r'bump fire|bump stock',None,{'FIR':'-'},'Bans bump-fire stocks (restrictive for firearms industry)','m'),
('guns_t',r'second amendment|\bfirearms? (rights|industry)|\bguns? rights',T1,{'FIR':'+'},'Trump action protecting gun rights','m'),
('guns_d',r'gun violence|firearms (threat|trafficking)|tracing of firearms|smart gun',None,{'FIR':'-'},'Gun-safety action (restrictive for firearms industry)',''),
# --- trade (generic)
('tariff_cut',r'(exempt|exclu|reduc|suspend|modif|lower|terminat|pause|delay).{0,60}(tariff|dut)|(tariff|dut).{0,60}(exempt|exclu|reduc|suspend|lower|pause|delay)|trade (agreement|deal)|framework for.{0,40}trade|reciprocal trade agreement',None,{'TRD':'+','TAR':'+'},'Tariff exemption/reduction or trade agreement lowers costs for importers and exporters','m'),
('tariff_new',r'(impos|increas|additional|reciprocal).{0,40}(tariff|dut)|adjusting imports|section 232|safeguard|tariff',T1,{'TRD':'0','TAR':'0','MAN':'0'},'New/raised tariffs: mixed (protective for some domestic producers; costly for importers and for exporters facing retaliation)',''),
('sanctions_generic',r'blocking property|sanction',None,{'FOR':'0'},'Sanctions action (unfavorable to the targeted country/persons)',''),
# --- gaming, tobacco, alcohol, sports
('sports',r'college sports|student.athletes?',T1,{'SPO':'+'},'Trump college-sports / sports action',''),
('cannabis',r'medical marijuana|cannabidiol|rescheduling|\bhemp\b',None,{'PHA':'0','AGR':'+'},'Cannabis/hemp rescheduling or rules',''),
('tobacco',r'(?<!alcohol, )tobacco (product|industr)|vaping|e-cigarette|nicotine',None,{'TOB':'0'},'Tobacco / vaping action',''),
]
CRX=[(r[0],re.compile(r[1],re.I),r[2],r[3],r[4],r[5]) for r in RULES]
def pres_of(date):
    d=date[:10]
    if d<'2009-01-20': return 'Bush'
    if d<'2017-01-20': return O
    if d<'2021-01-20': return T1
    if d<'2025-01-20': return B
    return T1
# Status-quo documents: skipped entirely (not 'high relevance')
SKIP=re.compile(r'continuation of (the )?national emergency|continuation of the emergency|^to modify the harmonized tariff schedule.*(technical|rectif)|delegation of (authority|functions)|order of succession|providing an order of succession|^designation of officers|adjustments? of certain rates of pay|closing of executive departments|federal pay|waiver of (the )?restriction on providing funds to the palestinian|unexpected urgent refugee|refugee admissions|presidential determination on refugee',re.I)
CFIUS=re.compile(r'regarding the (proposed )?(acquisition|takeover)|^presidential order|authorizing .{0,80}(to construct|to operate)',re.I)
def tag(title,date,abstract=''):
    s=(title or '')+' '+(abstract or '')
    if CFIUS.search(title or ''): return {},[]
    p=pres_of(date); out={}; hits=[]
    for rid,rx,pf,codes,why,conf in CRX:
        if pf and pf!=p: continue
        if pf is None and rid=='labor_d' and p==T1: continue
        if pf is None and rid=='guns_d' and p==T1: continue
        if rid=='tariff_new' and 'tariff_cut' in hits: continue
        if rx.search(s):
            new=False
            for c,dv in codes.items():
                if c not in out: out[c]=(dv,rid); new=True
            if new: hits.append(rid)
    return out,hits

# Landmark laws: industry-tier tagging (codes, direction) with the popular name. Dates/law numbers come from GovInfo BILLSTATUS.
LANDMARK={
'hr1-111':('American Recovery and Reinvestment Act',{'ENG':'+','TRA':'+','ROD':'+'},'Stimulus: clean-energy grants and credits, transportation and road funding'),
'hr3590-111':('Patient Protection and Affordable Care Act',{'HCR':'+','MED':'-','INS':'0'},'Coverage expansion (more insured patients for providers); medical-device excise tax'),
'hr4173-111':('Dodd-Frank Wall Street Reform and Consumer Protection Act',{'BAN':'-','FIN':'-'},'New capital, derivatives and consumer-finance rules for banks and financial firms'),
'hr3606-112':('JOBS Act',{'FIN':'+','SMB':'+'},'Eases securities rules for startups and crowdfunding'),
'hr22-114':('FAST Act',{'TRA':'+','ROD':'+'},'Five-year surface-transportation funding'),
'hr34-114':('21st Century Cures Act',{'PHA':'+','MED':'+'},'Faster FDA pathways and research funding'),
'hr1-115':('Tax Cuts and Jobs Act',{'TAX':'+'},'Cuts the corporate rate from 35% to 21%'),
's2155-115':('Economic Growth, Regulatory Relief, and Consumer Protection Act',{'BAN':'+'},'Rolls back parts of Dodd-Frank for small and mid-size banks'),
'hr2-115':('Agriculture Improvement Act of 2018 (farm bill)',{'AGR':'+'},'Farm programs; legalizes hemp'),
'hr2642-113':('Agricultural Act of 2014 (farm bill)',{'AGR':'+'},'Farm programs and crop insurance'),
'hr5430-116':('USMCA Implementation Act',{'TRD':'+','AGR':'+'},'Implements the U.S.–Mexico–Canada trade agreement'),
'hr748-116':('CARES Act',{'AVI':'+','SMB':'+','HCR':'+'},'Pandemic relief: airline payroll support, PPP loans, provider relief fund'),
'hr3684-117':('Infrastructure Investment and Jobs Act',{'TRA':'+','ROD':'+','TEC':'+','UTI':'+'},'Roads, transit, broadband and grid funding'),
'hr4346-117':('CHIPS and Science Act',{'CPI':'+','SCI':'+'},'$52.7B for semiconductor manufacturing and research'),
'hr5376-117':('Inflation Reduction Act',{'ENG':'+','PHA':'-','TAX':'-'},'Clean-energy credits; Medicare drug-price negotiation; 15% corporate minimum tax'),
's1582-119':('GENIUS Act',{'FIN':'+'},'Federal framework legalizing payment stablecoins'),
'hr1-119':('One Big Beautiful Bill Act',{'TAX':'+','ENG':'-','HCR':'-','MMM':'-'},'Extends 2017 tax cuts; phases out clean-energy credits; Medicaid cuts'),
'hr3633-119':('Digital Asset Market Clarity Act',{'FIN':'+'},'Crypto market-structure bill (passed House)'),
'hr302-115':('FAA Reauthorization Act of 2018',{'AVI':'+'},'Five-year FAA authorization'),
'hr3935-118':('FAA Reauthorization Act of 2024',{'AVI':'+'},'Five-year FAA authorization'),
}
NDAA=re.compile(r'National Defense Authorization Act',re.I)
