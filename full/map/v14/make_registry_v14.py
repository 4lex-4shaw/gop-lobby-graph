#!/usr/bin/env python3
"""Hand-entered registry of Trump crypto ventures (WLF/WLFI, USD1, $TRUMP, $MELANIA), their investors, partners and insiders.
Every tie carries a source URL, the source's date and a confidence class. Writes registry/crypto_entities_<D>.json and
evidence/crypto_investors_<TS>.csv. Append-only: re-running writes new timestamped files."""
import json, csv, datetime, os
HERE = os.path.dirname(os.path.abspath(__file__))
NOW = datetime.datetime.now(); TS = NOW.strftime('%Y%m%d_%H%M'); D = NOW.strftime('%Y%m%d')
# ---------------- sources ----------------
S = {
 'GP': ('https://static.worldlibertyfinancial.com/docs/us/gold-paper.pdf', '2026-12-08', 'WLF Gold Paper (fetched 2026-12-08; raw/wlf_goldpaper_20261208_0750.pdf)'),
 'DISC': ('https://docs.worldlibertyfinancial.com/legal/disclaimer', '2026-12-08', 'WLF legal disclaimer (raw/wlf_disclaimer_20261208_0750.html)'),
 'TTF': ('https://app.blockworks.com/projects/world-liberty-financial', '2026-08-18', 'WLF Token Transparency Filing on Blockworks (filed 2026-08-18; raw/blockworks_wlfi_ttf_webfetch_20261208_0752.md)'),
 'OGE25': ('https://extapps2.oge.gov/201/Presiden.nsf/PAS+Index/69AEAA9D7455ACD585258E27002DDEE1/$FILE/Donald-J-Trump-2026-278ANNUAL.pdf', '2026-06-29', "Trump OGE 278e annual, calendar 2025 (received 2026-06-29; raw/oge_trump_278e_cy2025_20261208_0754.pdf)"),
 'OGE24': ('https://extapps2.oge.gov/201/Presiden.nsf/PAS+Index/4EC9A8E6DD078F2985258CA9002C9377/$FILE/Trump,%20Donald%20J.%202025%20Annual%20278.pdf', '2025-06-13', 'Trump OGE 278e annual, calendar 2024 (filed 2025-06-13; raw/oge_trump_278e_cy2024_20261208_0756.pdf)'),
 'FORMD': ('https://www.sec.gov/Archives/edgar/data/2043140/000204314024000002/primary_doc.xml', '2024-10-30', 'World Liberty Financial, Inc. Form D (SEC)'),
 'FORMDA': ('https://www.sec.gov/Archives/edgar/data/2043140/000204314025000001/primary_doc.xml', '2025-07-03', 'World Liberty Financial, Inc. Form D/A (SEC)'),
 'SUNC': ('https://storage.courtlistener.com/recap/gov.uscourts.cand.468319/gov.uscourts.cand.468319.1.0.pdf', '2026-04-21', 'Complaint, Sun v. World Liberty Financial LLC, N.D. Cal. 3:26-cv-03360 (raw/courtlistener_cand468319_complaint_20261208_0802.pdf)'),
 'CDSUN': ('https://www.coindesk.com/tech/2025/09/04/world-liberty-financial-blacklists-justin-sun-s-address-with-usd107m-wlfi', '2025-09-04', 'CoinDesk (fetch got 429; read via search summary)'),
 'DWF': ('https://www.reuters.com/technology/crypto-firm-dwf-labs-buys-25-million-trumps-world-liberty-financial-tokens-2025-04-16/', '2025-04-16', 'Reuters (fetch 401; headline and DWF statement via search)'),
 'W3P': ('https://thenewscrypto.com/web3port-invests-10-million-in-trumps-world-liberty-financial/', '2025-01-27', 'TheNewsCrypto, citing Web3Port X post (raw/thenewscrypto_web3port_20261208_0801.html)'),
 'AQUA': ('https://www.reuters.com/business/finance/uae-fund-buys-100-million-trumps-world-liberty-tokens-2025-06-27/', '2025-06-27', 'Reuters (fetch 401; headline via search); amount and date also in the WLF Token Transparency Filing'),
 'ARYAM': ('https://www.cnbc.com/2026/02/01/spy-sheikh-stake-trump-crypto.html', '2026-02-01', 'CNBC, following WSJ 2026-01-31; WLF spokesman David Wachsman confirmed the deal to the NYT (raw/cnbc_tahnoon_20261208_0750.html)'),
 'ALT5_8K': ('https://www.sec.gov/Archives/edgar/data/862861/000164117225022905/form8-k.htm', '2025-08-11', 'ALT5 Sigma 8-K (SEC)'),
 'ALT5_CL': ('https://www.sec.gov/Archives/edgar/data/862861/000164117225024661/ex99-1.htm', '2025-08-18', 'ALT5 Sigma 8-K ex.99.1, closing release (SEC)'),
 'ALT5_10K': ('https://www.sec.gov/Archives/edgar/data/862861/000149315226016259/form10-k.htm', '2026-04-13', 'ALT5 Sigma 10-K FY2025 (SEC)'),
 'ALT5_10Q': ('https://www.sec.gov/Archives/edgar/data/862861/000149315226051057/form10-q.htm', '2026-11-12', 'AI Financial Corp (fka ALT5 Sigma) 10-Q, quarter to 2026-09-26 (SEC)'),
 'ALT5_P25': ('https://www.sec.gov/Archives/edgar/data/862861/000149315225015033/formdef14a.htm', '2025-09-26', 'ALT5 Sigma DEF 14A, 5% holders from Schedule 13G (SEC)'),
 'ALT5_P26': ('https://www.sec.gov/Archives/edgar/data/862861/000149315226004893/formdef14a.htm', '2026-02-03', 'ALT5 Sigma DEF 14A, 5% holders from Schedule 13G (SEC)'),
 'HUT8': ('https://www.sec.gov/Archives/edgar/data/1964789/000110465925105874/hut-20250930x10q.htm', '2025-11-04', 'Hut 8 Corp 10-Q, quarter to 2025-09-30 (SEC)'),
 'MGX': ('https://cointelegraph.com/news/eric-trump-usd1-used-2-b-mgx-investment-binance', '2025-05-01', 'Cointelegraph, Eric Trump at Token2049 Dubai (raw/cointelegraph_usd1_mgx_20261208_0801.html)'),
 'BNBCODE': ('https://cryptoslate.com/binance-allegedly-wrote-the-code-for-wlfis-stablecoin-usd1/', '2025-07-11', 'CryptoSlate, following Bloomberg (raw/cryptoslate_binance_code_20261208_0801.html)'),
 'FORBES87': ('https://www.forbes.com/sites/zacheverson/2026/02/09/trump-stablecoin-usd1-binance-holds-87-percent/', '2026-02-09', 'Forbes (fetch 403; figure via search summary)'),
 'BULLISH': ('https://www.sec.gov/Archives/edgar/data/1872195/000110465925080039/tm2523806d1_ex99-1.htm', '2025-08-19', 'Bullish 6-K ex.99.1, IPO proceeds received in stablecoins (SEC)'),
 'MMA': ('https://www.sec.gov/Archives/edgar/data/1981519/000149315225029508/ex99-1.htm', '2025-12-30', 'Mixed Martial Arts Group 6-K ex.99.1 (SEC)'),
 'EUDA': ('https://www.sec.gov/Archives/edgar/data/1847846/000149315225028782/ex99-1.htm', '2025-12-22', 'EUDA Health 6-K ex.99.1 (SEC)'),
 'MFI': ('https://www.sec.gov/Archives/edgar/data/1940941/000162828026061240/mfi-20260630x6kxexx992.htm', '2026-09-10', 'mF International 6-K ex.99.2, half-year to 2026-06-30 (SEC)'),
 'PKLOI': ('https://www.dawn.com/news/1906732', '2025-04-26', 'Dawn; WLF and Pakistan Crypto Council letter of intent'),
 'PKMOU': ('https://www.arabnews.pk/pakistan/pakistan-signs-pact-with-trump-linked-crypto-firm-to-explore-digital-payments-2629279', '2026-01-14', 'Arab News Pakistan; also Reuters exclusive 2026-01-14 (raw/arabnews_pk_mou_20261208_0801.html)'),
 'TMEME': ('https://gettrumpmemes.com/', '2026-12-08', 'gettrumpmemes.com (raw/gettrumpmemes_20261208_0756.html)'),
 'UNLOCK': ('https://www.cnbc.com/2025/04/25/trump-meme-coin-insiders-to-wait-additional-90-days-before-selling.html', '2025-04-25', 'CNBC (raw/cnbc_trump_unlock_delay_20261208_0801.html)'),
 'LB': ('https://static01.nyt.com/newsgraphics/documenttools/407eb0c67d5b6076/a54b3a3c-full.pdf', '2025-05-12', 'Official $TRUMP dinner winners list (top 25 usernames, wallet prefixes, holdings), as published and hosted by the NYT (raw/nyt_trump_leaderboard_20261208_0756.pdf)'),
 'DEC': ('https://decrypt.co/321333/trump-crypto-dinner-who-is-going', '2025-05-21', 'Decrypt (raw/decrypt_dinner_20261208_0756.html)'),
 'FOR': ('https://fortune.com/crypto/2025/05/12/trump-memecoin-dinner-justin-sun-memecore-kain-warwick/', '2025-05-12', 'Fortune (raw/fortune_dinner_20261208_0756.html)'),
 'CTD': ('https://cointelegraph.com/magazine/who-attended-trumps-controversial-memecoin-dinner', '2025-05-23', 'Cointelegraph Magazine (raw/cointelegraph_dinner_20261208_0756.html)'),
 'CCX': ('https://www.chaincatcher.com/en/article/2181175', '2025-05-13', 'ChainCatcher on Sheldon Xia (raw/chaincatcher_sheldon_20261208_0758.html)'),
 'FRGT1': ('https://www.sec.gov/Archives/edgar/data/1687542/000164117225007246/ex99-1.htm', '2025-04-30', 'Freight Technologies 8-K ex.99.1 (SEC)'),
 'FRGT2': ('https://www.sec.gov/Archives/edgar/data/1687542/000149315225026794/ex99-1.htm', '2025-12-09', 'Freight Technologies 6-K ex.99.1 (SEC)'),
 'GDC1': ('https://www.sec.gov/Archives/edgar/data/1641398/000121390025042662/ea024182001ex99-1_gdculture.htm', '2025-05-13', 'GD Culture Group 8-K ex.99.1 (SEC)'),
 'GDC2': ('https://www.sec.gov/Archives/edgar/data/1641398/000121390026035630/ea0281725-10k_gdculture.htm', '2026-03-27', 'GD Culture Group 10-K FY2025 (SEC)'),
 'ATXG': ('https://www.sec.gov/Archives/edgar/data/1650101/000164117225010577/ex99-1.htm', '2025-05-15', 'Addentax 8-K ex.99.1 (SEC)'),
 'NMAX1': ('https://www.sec.gov/Archives/edgar/data/2026478/000121390025109986/ea026546601ex99-1_newsmax.htm', '2025-11-13', 'Newsmax 8-K ex.99.1 (SEC)'),
 'NMAX2': ('https://www.sec.gov/Archives/edgar/data/2026478/000202647826000026/nmax-20251231.htm', '2026-03', 'Newsmax 10-K FY2025 (SEC)'),
 'CANARY': ('https://www.sec.gov/Archives/edgar/data/2083122/000199937125012002/trump-s1_082625.htm', '2025-08-26', 'Canary TRUMP Coin ETF S-1 (SEC); S-1/A 2026-02-13'),
 'HUR': ('https://storage.courtlistener.com/recap/gov.uscourts.nysd.642202/gov.uscourts.nysd.642202.205.1.pdf', '2025-10-21', 'Second amended class action complaint, Hurlock v. Kelsier Ventures, S.D.N.Y. 1:25-cv-03891 (raw/courtlistener_nysd642202_hurlock_SAC_20261208_0804.pdf)'),
 'BBM': ('https://blog.bubblemaps.io/huge-sell-offs-on-melania/', '2025-04-08', 'Bubblemaps (raw/bubblemaps_melania_20261208_0801.html)'),
 'IBTM': ('https://www.ibtimes.com/moving-away-decentralization-melania-tokenomics-draws-flak-crypto-3760032', '2025-01-20', 'IBTimes, screenshot of melaniameme.com allocation (raw/ibtimes_melania_tokenomics_20261208_0813.html)'),
 'MELT': ('https://melaniameme.com/', '2025-04-04', 'melaniameme.com Terms (last modified 2025-04-04), in the site bundle (raw/melaniameme_index_js_20261208_0812.js.gz)'),
 'REUTFEES': ('https://www.reuters.com/', '2025-05-12', 'Reuters citing Chainalysis (fetch 401; figure via search summaries)'),
}
def src(k): return {'url': S[k][0], 'date': S[k][1], 'note': S[k][2]}
# ---------------- vehicles (kind T) ----------------
V = [
 dict(id='WLF', name='World Liberty Financial (WLF Holdco LLC / World Liberty Financial, Inc.)', status='Trump-family venture',
      sub='Trump-family crypto venture · DeFi platform and WLFI governance token (DT Marks DEFI 38.25% of WLF Holdco; 75% of net protocol revenue)',
      control='DT Marks DEFI LLC (Trump 69% via DTTM Operations, Trump family members 30%) owns 38.25% of WLF Holdco LLC (75% at end-2024, about 40% from June 2025) and is entitled to 75% of net protocol revenues after a $15M reserve; it was allocated 22.5B WLFI. Trump is listed as co-founder emeritus; Eric Trump, Donald Trump Jr. and Barron Trump as co-founders; Zach Witkoff is CEO.',
      ids='SEC CIK 2043140 (World Liberty Financial, Inc.); Form D filed 2024-10-30', disclosure='Token-sale totals are self-reported (Token Transparency Filing); Form D reports U.S. accredited sales only; buyers in public rounds are not named.',
      sources=['GP', 'DISC', 'TTF', 'OGE25', 'OGE24', 'FORMD', 'FORMDA']),
 dict(id='DTMD', name='DT Marks DEFI LLC', status='Trump-controlled', sub='Trump-controlled · holds the Trump stake in World Liberty Financial',
      control='Owned 1% DT Marks Defi Member Corp, 69% DTTM Operations LLC (Trump), 30% Trump family members (OGE 278e, calendar 2025, line 124). Promoter on the WLF Form D (Jupiter, FL).',
      ids='OGE 278e line 124 (F/K/A DT Tower II LLC)', disclosure='Proceeds reported on Trump\'s OGE 278e; buyers of the equity are not named there.', sources=['OGE25', 'FORMDA']),
 dict(id='USD1', name='USD1 stablecoin (Stablecoin Holdco LLC / SC Financial Technologies, WLF)', status='Trump-family venture',
      sub='Trump-family crypto venture · USD1 dollar stablecoin issued under World Liberty Financial (BitGo custody)',
      control='DT Marks SC LLC (Trump 69% via DTTM Operations, family 30%) owns 38.25% of Stablecoin Holdco LLC (OGE 278e calendar 2025, line 114). USD1 is WLF\'s stablecoin, custodied by BitGo on Ethereum, BNB Chain, Solana and Tron (Token Transparency Filing).',
      ids='OGE 278e lines 114 and 204', disclosure='Reserve attestations are published by WLF; holders are on-chain and not named.', sources=['OGE25', 'TTF']),
 dict(id='DTSC', name='DT Marks SC LLC', status='Trump-controlled', sub='Trump-controlled · holds the Trump stake in the USD1 stablecoin business',
      control='Owned 1% DT Marks SC Member Corp, 69% DTTM Operations LLC, 30% Trump family members; holds 38.25% of Stablecoin Holdco LLC (OGE 278e calendar 2025, line 114).',
      ids='OGE 278e line 114', disclosure='Buyers of the Class C units are not named on the 278e.', sources=['OGE25']),
 dict(id='TRUMP', name='$TRUMP memecoin (Official Trump Meme)', status='Trump-linked',
      sub='Trump-linked crypto venture · $TRUMP Solana memecoin (80% held by CIC Digital and Fight Fight Fight LLC, 3-year unlock)',
      control='CIC Digital LLC (Trump Organization affiliate, 100% DJT Revocable Trust) and Fight Fight Fight LLC together own 80% of the 1B supply, unlocking over 3 years; 200M were released at launch on 2025-01-17. CIC Digital and Celebration Cards LLC (owner of Fight Fight Fight) receive trading revenue.',
      ids='Solana mint 6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN; TRON TXZQuyCasxN42bjAcYpP2xwYVMCF6gHBnv', disclosure='Holders are on-chain; only the dinner leaderboard (top 25 usernames) was published. Fight Fight Fight\'s own revenue is undisclosed.',
      sources=['TMEME', 'UNLOCK', 'OGE25']),
 dict(id='CIC', name='CIC Digital LLC', status='Trump-controlled', sub='Trump-controlled · licenses Trump name for NFTs and the $TRUMP memecoin',
      control='Owned 100% by the Donald J. Trump Revocable Trust; Trump was manager until 2025-01-09 (OGE 278e calendar 2025, part 1 and line 21).',
      ids='OGE 278e line 21', disclosure='Royalties reported on Trump\'s OGE 278e.', sources=['OGE25', 'TMEME']),
 dict(id='MELANIA', name='$MELANIA memecoin (Melania Meme)', status='Trump-family venture',
      sub='Trump-family crypto venture · $MELANIA Solana memecoin (site and marks owned by MKT World LLC)',
      control='melaniameme.com and the Melania Meme marks are the property of MKT World, LLC, which receives a transaction fee on each coin sold through the linked exchange (site terms, last modified 2025-04-04). MKT World LLC is listed as a spouse asset on Trump\'s OGE 278e. Launch allocation shown on the site in January 2025: 35% team vesting, 20% treasury, 20% community, 15% public, 10% liquidity (press screenshot).',
      ids='Solana mint FUAfBo2jgks6gB4Z4LfZkqSZgzNucisEHqnNebaRxM1P', disclosure='No filing names MELANIA revenue; MKT World\'s 2025 "NFTs and other collectibles" license income ($6,011,259) is not attributed to MELANIA here.',
      sources=['MELT', 'OGE25', 'IBTM', 'BBM', 'HUR']),
 dict(id='MKT', name='MKT World LLC (Melania Trump)', status='Trump-family controlled', sub='Trump-family controlled · Melania Trump company behind $MELANIA, NFTs, book and film',
      control='Listed under the spouse\'s assets on Trump\'s OGE 278e (Palm Beach, FL): set up for appearances, NFT and collectible sales, and net proceeds of the book and film "Melania"; calendar 2025 license income: film $10,710,000, NFTs and other collectibles $6,011,259, book $521,161.',
      ids='OGE 278e part 5 line 3', disclosure='Memecoin fees are not broken out.', sources=['OGE25', 'OGE24', 'MELT']),
]
# ---------------- new non-vehicle nodes (kind Y) ----------------
Y = [
 ('SUN', 'Justin Sun (Blue Anthem Ltd)', 'Investor · individual (Tron founder; via Blue Anthem Ltd and Black Anthem Ltd, BVI)'),
 ('DWF', 'DWF Labs', 'Investor · crypto market maker'),
 ('W3P', 'Web3Port', 'Investor · crypto firm'),
 ('AQUA', 'Aqua 1 Foundation', 'Investor · UAE-based fund'),
 ('ARYAM', 'Aryam Investment 1 (Sheikh Tahnoon-backed)', 'Investor · Abu Dhabi investment vehicle'),
 ('ALT5', 'ALT5 Sigma Corp (now AI Financial Corp)', 'Investor · Nasdaq WLFI treasury company (ALTS, later AIFC)'),
 ('HUT8', 'Hut 8 Corp', 'Investor · Nasdaq bitcoin miner (parent of American Bitcoin, co-founded by Eric Trump)'),
 ('MGX', 'MGX (Abu Dhabi)', 'Partner · Abu Dhabi state-backed AI investment fund'),
 ('WLFPUB', 'WLFI public token-sale buyers (unattributed)', 'Investor · aggregate of public sale rounds 1 and 2'),
 ('FRGT', 'Freight Technologies, Inc. (Fr8Tech)', 'Investor · Nasdaq company with a $TRUMP treasury'),
 ('GDC', 'GD Culture Group', 'Plan · Nasdaq company (announced bitcoin and $TRUMP reserve)'),
 ('ATXG', 'Addentax Group', 'Plan · Nasdaq company (announced bitcoin and $TRUMP plan)'),
 ('CANARY', 'Canary Capital (Canary TRUMP Coin ETF)', 'Plan · ETF sponsor (S-1 filed)'),
 ('FFF', 'Fight Fight Fight LLC (Bill Zanker)', 'Partner · co-owner of the $TRUMP allocation (owned by Celebration Cards LLC)'),
 ('AMG', 'AMG (Chase Herro and Zachary Folkman)', 'Insider · WLF co-founder entity (Puerto Rico)'),
 ('WCD', 'WC Digital Fi LLC (Witkoff family)', 'Insider · WLF co-founder entity (Miami)'),
 ('ZW', 'Zach Witkoff', 'Insider · individual (WLF CEO; ALT5 chairman)'),
 ('ERIC', 'Eric Trump', 'Insider · individual (WLF co-founder; ALT5 board observer)'),
 ('DJTJR', 'Donald Trump Jr.', 'Insider · individual (WLF co-founder)'),
 ('BARRON', 'Barron Trump', 'Insider · individual (WLF co-founder)'),
 ('EXO', 'ExodusPoint Capital', 'Investor · hedge fund (5%+ of ALT5 shares)'),
 ('SOUL', 'Soul Ventures Holdings Ltd', 'Investor · BVI company (5%+ of ALT5 shares)'),
 ('CRCM', 'CRCM LP', 'Investor · fund (5%+ of ALT5 shares)'),
 ('BITGO', 'BitGo', 'Partner · USD1 custodian'),
 ('MMA', 'Mixed Martial Arts Group (MMA.INC)', 'Partner · NYSE American company (MOU with WLF)'),
 ('EUDA', 'EUDA Health Holdings', 'Partner · Nasdaq company (QB token swaps in USD1)'),
 ('MFI', 'mF International', 'Partner · Nasdaq company holding USD1'),
 ('MEMECORE', 'MemeCore', '$TRUMP holder · crypto project (leaderboard #2)'),
 ('HYPER', 'Hyperithm (Sangrok Oh)', '$TRUMP holder · crypto asset manager (leaderboard #13)'),
 ('XIA', 'Sheldon Xia (BitMart founder)', '$TRUMP holder · individual (self-identified top 25)'),
 ('OGLE', 'Ogle (Glue founder, WLF adviser)', '$TRUMP holder · pseudonymous individual (leaderboard #22)'),
 ('EV', 'EV (@HardSnipe), self-identified', '$TRUMP holder · pseudonymous individual (leaderboard #12; not independently confirmed)'),
 ('ODOM', 'ODOM memecoin project wallet (Lamar Odom)', '$TRUMP holder · project wallet (leaderboard #51)'),
 ('WARWICK', 'Kain Warwick (Infinex, Synthetix)', '$TRUMP holder · individual (dinner qualifier, rank not published)'),
 ('KRONOS', 'Kronos Research', '$TRUMP holder · trading firm (dinner qualifier, rank not published)'),
 ('DERIU', 'Vincent Deriu', '$TRUMP holder · individual (dinner qualifier, rank not published)'),
 ('MORTEN', 'Morten Christensen (AirdropAlert)', '$TRUMP holder · individual (dinner qualifier, hedged position)'),
 ('ZIEL', 'ZielonoMi', '$TRUMP holder · pseudonymous individual (dinner qualifier)'),
 ('PINTO', 'Nicholas Pinto', '$TRUMP holder · individual (dinner qualifier)'),
 ('LB26', '$TRUMP dinner qualifiers ranked 26–220 (unattributed)', '$TRUMP holder · aggregate of leaderboard wallets'),
 ('KELSIER', 'Kelsier Ventures (Hayden Davis)', 'Alleged · $MELANIA launch operator (alleged in a civil suit)'),
 ('METEORA', 'Meteora (Benjamin Chow)', 'Alleged · Solana liquidity protocol (alleged in a civil suit)'),
]
# leaderboard top 25 (official PDF order). rank, username, wallet prefix…suffix, current holding, time-weighted, node id if attributed
LB = [(1, 'Sun', '8NBE…CMBE', 1432003.302, 1319904.266, 'SUN'), (2, 'MeCo', 'HLJ2…XYqh', 1391538.19, 1267295.642, 'MEMECORE'), (3, 'CASE', '8UC7…fz8G', 400000, 423330.544, None),
      (4, 'GAnt', '86XL…fCMq', 500034.299, 401698.894, None), (5, 'REKT', 'BwsW…aWMy', 443686.993, 387587.927, None), (6, 'Woo', 'Bwoe…DgQn', 1000001, 334530.001, None),
      (7, 'SKY', '7M63…CbFg', 290000.905, 263634.894, None), (8, 'Toni', '9f6e…Csq2', 285876.647, 255391.383, None), (9, 'ivo', 'KMhc…A3JB', 102088.884, 238457.03, None),
      (10, 'Niu', '3tM5…igEK', 309029.451, 230579.774, None), (11, 'NACH', '8aKc…HrxC', 307018.095, 229120.65, None), (12, 'EV.', 'oYtx…HpCb', 222992.82, 222594.814, 'EV'),
      (13, 'HYPE', 'GUAf…PiZo', 250099.007, 219573.594, 'HYPER'), (14, 'VISN', '54zf…Q2sA', 254899.795, 218935.434, None), (15, 'wu.', 'FZp4…Qk1c', 220000, 214557.557, None),
      (16, 'JIGL', '55zA…BjaG', 92916.998, 211114.406, None), (17, 'MTGA', 'QAKX…4338', 150000, 198316.294, None), (18, 'Xia', 'F5xh…bk15', 174277.296, 193979.518, 'XIA'),
      (19, 'PW21', 'DDus…ZyAq', 240021, 193563.053, None), (20, 'MEOW', '2muG…sJTh', 200000, 192462.676, None), (21, 'coda', '5KCF…teBv', 259305.196, 190016.089, None),
      (22, 'ogle', 'A5CF…hjGo', 250146.026, 189380.514, 'OGLE'), (23, 'Top', '7X6V…cShS', 14.607, 182642.815, None), (24, 'GHP', 'DyzM…SXLJ', 203342.637, 181417.347, None),
      (25, 'noah', '7jyF…UeZW', 0, 169760.128, None)]
for r, u, w, cur, tw, nid in LB:
    if nid is None: Y.append((f'LB{r:02d}', f"$TRUMP leaderboard #{r} '{u}' (wallet {w}, unattributed)", '$TRUMP holder · wallet (no public attribution)'))
# existing map nodes (index, exact name for assertion)
EX = {'TRUMPD': (18433, 'Donald J. Trump'), 'WITKOFF': (18481, 'Steven Witkoff'), 'WITKOFFG': (19234, 'The Witkoff Group LLC'), 'BINANCE': (2692, 'Binance Holdings Ltd.'),
      'BULLISH': (7049, 'BULLISH GLOBAL'), 'JANE': (3880, 'JANE STREET GROUP, LLC'), 'NEWSMAX': (4978, 'NEWSMAX MEDIA, INC.'), 'PAK': (2751, 'The Islamic Republic of Pakistan')}
# ---------------- ties ----------------
# ty: BUY 61, DEAL 62, PROC 63, ROLE 64, HOLD 65, G13 66, PLAN 67, ALLEG 68 ; conf: filed | onchain | press | alleged
T = []
def tie(s, t, ty, amt, date, conf, basis, sk, note='', extra=None):
    T.append(dict(src=s, tgt=t, ty=ty, amount=amt, date=date, conf=conf, basis=basis, source=sk, note=note, records=extra or []))
# -- WLF structure and roles
tie('TRUMPD', 'DTMD', 'ROLE', 0, '2024-09', 'filed', 'Owns DT Marks DEFI via DTTM Operations LLC (69%); Trump family members 30%', 'OGE25')
tie('TRUMPD', 'DTSC', 'ROLE', 0, '2025', 'filed', 'Owns DT Marks SC via DTTM Operations LLC (69%); Trump family members 30%', 'OGE25')
tie('TRUMPD', 'CIC', 'ROLE', 0, '2022-03', 'filed', 'CIC Digital LLC is 100% owned by the Donald J. Trump Revocable Trust; Trump was manager until 2025-01-09', 'OGE25')
tie('TRUMPD', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'Listed as co-founder emeritus (Token Transparency Filing); 75% of net protocol revenue flows to DT Marks DEFI', 'TTF')
tie('DTMD', 'WLF', 'ROLE', 0, '2024-10~2026-06', 'filed', 'Holds 38.25% of WLF Holdco LLC (calendar 2025; 75% at end-2024); 22.5B WLFI allocated; 75% of net protocol revenue after a $15M reserve', 'OGE25', 'Stake history: OGE CY2024 278e 75%; Forbes 2025-06-19 60%→40%; OGE CY2025 38.25%.')
tie('DTSC', 'USD1', 'ROLE', 0, '2025', 'filed', 'Holds 38.25% of Stablecoin Holdco LLC', 'OGE25')
tie('WLF', 'USD1', 'ROLE', 0, '2025-03', 'filed', 'USD1 is World Liberty Financial\'s stablecoin (Token Transparency Filing)', 'TTF')
tie('CIC', 'TRUMP', 'ROLE', 0, '2025-01', 'filed', 'Co-owns, with Fight Fight Fight LLC, 80% of the $TRUMP supply (3-year unlock); receives trading revenue', 'TMEME')
tie('FFF', 'TRUMP', 'ROLE', 0, '2025-01', 'filed', 'Co-owns, with CIC Digital LLC, 80% of the $TRUMP supply; its owner Celebration Cards LLC receives trading revenue', 'TMEME', 'Bloomberg (2025-10-08) reported Fight Fight Fight sought at least $200M for a $TRUMP treasury company (plan only, not drawn).')
tie('MKT', 'MELANIA', 'ROLE', 0, '2025-01', 'filed', 'Owns melaniameme.com and the Melania Meme marks; receives a transaction fee on each coin sold through the linked exchange', 'MELT')
tie('AMG', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'Co-founder entity of Chase Herro and Zachary Folkman (COO); with WC Digital Fi allocated 7.5B WLFI and 25% of net protocol revenue', 'GP')
tie('WCD', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'Witkoff family co-founder entity; promoter on the WLF Form D; with AMG allocated 7.5B WLFI and 25% of net protocol revenue', 'GP')
tie('WITKOFF', 'WCD', 'ROLE', 0, '2024-09', 'filed', 'Witkoff family entity; Steve Witkoff listed as WLF co-founder emeritus', 'TTF')
tie('ZW', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'WLF co-founder and CEO', 'TTF')
tie('ZW', 'ALT5', 'ROLE', 0, '2025-08', 'filed', 'Chairman of ALT5 Sigma from the WLFI treasury deal', 'ALT5_8K')
tie('ERIC', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'WLF co-founder', 'TTF')
tie('ERIC', 'ALT5', 'ROLE', 0, '2025-08', 'filed', 'ALT5 Sigma board observer from the WLFI treasury deal', 'ALT5_8K')
tie('DJTJR', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'WLF co-founder', 'TTF')
tie('DJTJR', 'MMA', 'ROLE', 0, '2025-12-30', 'filed', 'Strategic adviser to MMA.INC (named in the 2025-12-30 6-K)', 'MMA')
tie('BARRON', 'WLF', 'ROLE', 0, '2024-09', 'filed', 'WLF co-founder ("DeFi visionary")', 'TTF')
tie('SUN', 'WLF', 'ROLE', 0, '2024-11-25', 'filed', 'Named WLF adviser on 2024-11-25 and granted 1B WLFI for the role (his own complaint)', 'SUNC')
tie('OGLE', 'WLF', 'ROLE', 0, '2025-05', 'press', 'Described as WLF adviser', 'DEC')
# -- proceeds to Trump entities (OGE)
tie('WLF', 'DTMD', 'PROC', 301875000, '2025', 'filed', 'Calendar 2025: net proceeds from equity sale in WLF Holdco $65,625,000 (line 124.2) and token-sale proceeds distributed by WLF $236,250,000 (line 124.3)', 'OGE25',
    'Lines 124.4–124.12 list wallets holding token-sale proceeds (USD $42.25M, USDC $56.04M, ETH $150.61M, BTC $33.46M and others); they may overlap with line 124.3 and are not added. Calendar 2024: World Liberty Financial, Inc. reported $57,355,532 of token-sale income (OGE CY2024 line 391), not counted here.',
    [dict(amount=65625000, date='2025'), dict(amount=236250000, date='2025')])
tie('USD1', 'DTSC', 'PROC', 196875000, '2025', 'filed', 'Calendar 2025: $196,875,000 from capital contribution by new member(s) of Stablecoin Holdco and sale of Class C units (line 114)', 'OGE25', 'Line 204.1 "Stablecoin Business" income $8,326,828 not added.')
tie('TRUMP', 'CIC', 'PROC', 635068835, '2025', 'filed', 'Calendar 2025 royalties under the license agreement with Celebration Coins (line 21.6; CIC Digital line covers "NFTs and meme coins")', 'OGE25',
    'Press: Chainalysis estimated $320M in $TRUMP trading fees to the creators by May 2025 (Reuters 2025-05-12); not added.')
# -- WLFI buyers
tie('SUN', 'WLF', 'BUY', 45000000, '2024-11-25', 'filed', 'Bought 2B WLFI for $30M on 2024-11-25 and 1B for $15M in January 2025 via Blue Anthem Ltd (his own complaint); plus 1B adviser grant', 'SUNC',
    'Widely reported as $75M; the complaint states $45M. WLF froze about 595M unlocked WLFI in his wallet in September 2025 (CoinDesk 2025-09-04); Sun sued on 2026-04-21. Counted inside the public-round total.',
    [dict(amount=30000000, date='2024-11'), dict(amount=15000000, date='2025-01')])
tie('WLFPUB', 'WLF', 'BUY', 550000000, '2024-10~2025-03', 'filed', 'Public round 1: 20B WLFI at $0.015 ($300M), 2024-10-15 to January 2025; round 2: 5B at $0.05 ($250M), closed by 2025-03-14 (WLF Token Transparency Filing)', 'TTF',
    'Includes Justin Sun\'s $45M. Form D/A: U.S. accredited buyers paid $52,133,139 (1,966 investors). Buyers are not named.')
tie('DWF', 'WLF', 'BUY', 25000000, '2025-04-16', 'press', 'Bought $25M of WLFI (DWF statement, Reuters)', 'DWF', 'Also a USD1 liquidity provider on Bitget (Token Transparency Filing).')
tie('W3P', 'WLF', 'BUY', 10000000, '2025-01-27', 'press', 'Said it invested $10M in WLF (its own X post, as reported)', 'W3P', 'May be inside the public-round total.')
tie('AQUA', 'WLF', 'BUY', 100000000, '2025-06-26', 'press', 'Bought $100M of WLFI (WLF announcement; Reuters)', 'AQUA', 'Aqua 1 also put a $20M convertible note into Above Food (6-K 2025-09-04).')
tie('ARYAM', 'WLF', 'BUY', 500000000, '2025-01-16', 'press', 'Agreed to pay $500M for 49% of WLF, signed by Eric Trump; $250M upfront, about $187M to DT Marks DEFI and DT Marks SC (WSJ via CNBC); two Aryam/G42 executives joined the WLF board', 'ARYAM',
    'WLF spokesman confirmed the deal to the NYT; the amounts are press-reported. Reported days before Trump took office; WSJ linked it to the later US–UAE AI-chip framework.')
tie('ALT5', 'WLF', 'BUY', 1456717130, '2025-08', 'filed', 'Bought 7,283,585,650 WLFI at $0.20 (tranche 1: 3.75B in exchange for its shares; tranche 2: 3,533,585,650 for cash); cost $1,456,717,130 (10-K)', 'ALT5_10K',
    'Tranche 2 is given as 3,584,000,000 in the 10-Q. 10-Q to 2026-09-26: still holds 7,283,585,650 WLFI, fair value about $417.4M; 378,310,114 WLFI pledged as collateral.', [dict(amount=750000000, date='2025-08'), dict(amount=706717130, date='2025-08')])
tie('HUT8', 'WLF', 'BUY', 25000000, '2025-08', 'filed', 'Token purchase agreement for 100M WLFI at $0.25 ($25.0M cash), tokens received October 2025 (10-Q)', 'HUT8')
# -- deals / partners
tie('WLF', 'ALT5', 'DEAL', 750000000, '2025-08-12', 'filed', 'Lead investor in the $750M private placement (1M shares plus 99M pre-funded warrants at $7.50), paid in WLFI; also holds warrants for 20M shares; lent $15M (drawn 2026-01-29)', 'ALT5_8K',
    'Kraken served as asset manager; A.G.P. was placement agent (closing release 2025-08-18).')
tie('MGX', 'USD1', 'DEAL', 2000000000, '2025-05-01', 'press', 'MGX\'s $2B investment in Binance was settled in USD1 (announced by Eric Trump and Zach Witkoff at Token2049)', 'MGX', 'MGX is chaired by Sheikh Tahnoon bin Zayed; Binance and MGX announced the $2B investment on 2025-03-12.')
tie('BINANCE', 'USD1', 'DEAL', 0, '2025-05', 'press', 'Binance reportedly wrote USD1\'s smart-contract code (Bloomberg via CryptoSlate, 2025-07-11) and held about 87% of USD1 supply (Forbes, 2026-02-09)', 'BNBCODE')
tie('BULLISH', 'USD1', 'DEAL', 0, '2025-08-19', 'filed', 'Received part of its $1.15B IPO proceeds in USD1, among eight stablecoins (per-coin amounts not disclosed)', 'BULLISH')
tie('BITGO', 'USD1', 'DEAL', 0, '2025-03', 'filed', 'Custodian of USD1 reserves (Token Transparency Filing)', 'TTF')
tie('DWF', 'USD1', 'DEAL', 0, '2025-05', 'filed', 'USD1 liquidity provider on Bitget (Token Transparency Filing)', 'TTF')
tie('PAK', 'WLF', 'DEAL', 0, '2025-04-26', 'press', 'Pakistan Crypto Council letter of intent with WLF (sandbox, tokenization, stablecoin remittances)', 'PKLOI')
tie('PAK', 'USD1', 'DEAL', 0, '2026-01-14', 'press', 'Pakistan memorandum of understanding with SC Financial Technologies, a WLF affiliate, to explore USD1 for cross-border payments', 'PKMOU')
tie('MMA', 'WLF', 'DEAL', 0, '2025-12-30', 'filed', 'Strategic MOU with WLF to build a USD1-backed token economy; WLF joins its advisory board (6-K)', 'MMA')
tie('EUDA', 'USD1', 'DEAL', 0, '2025-12-22', 'filed', 'QB token swaps in USD1 (6-K)', 'EUDA')
tie('MFI', 'USD1', 'DEAL', 0, '2026-06', 'filed', 'Lists USD1 among its digital assets (6-K, half-year to 2026-06-30)', 'MFI')
# -- 13G holders of ALT5
tie('EXO', 'ALT5', 'G13', 5856700, '2025-08-18', 'filed', 'Schedule 13G: 5,856,700 shares (filed 2025-08-18)', 'ALT5_P25')
tie('JANE', 'ALT5', 'G13', 10061351, '2025-08-19', 'filed', 'Schedule 13G: 10,061,351 shares (filed 2025-08-19)', 'ALT5_P25')
tie('SOUL', 'ALT5', 'G13', 11333200, '2025-08-26', 'filed', 'Schedule 13G: 11,333,200 shares (filed 2025-08-26)', 'ALT5_P25')
tie('CRCM', 'ALT5', 'G13', 8970883, '2025-10-27', 'filed', 'Schedule 13G: 8,970,883 shares (filed 2025-10-27)', 'ALT5_P26')
# -- $TRUMP buyers and plans
tie('FRGT', 'TRUMP', 'BUY', 2000000, '2025-05', 'filed', 'Bought 170,172 $TRUMP for $2,000,000 under a $20M note facility; sold 167,492, held 2,680 at 2025-09-30', 'FRGT2', '$20M facility announced 2025-04-29 (8-K ex.99.1).')
tie('GDC', 'TRUMP', 'PLAN', 0, '2025-05-12', 'filed', 'Announced a $300M equity line to buy bitcoin and $TRUMP; FY2025 10-K shows 7,500 BTC and no $TRUMP', 'GDC1')
tie('ATXG', 'TRUMP', 'PLAN', 0, '2025-05-15', 'filed', 'Announced talks on an $800M share swap for bitcoin and $TRUMP; no purchase reported', 'ATXG')
tie('NEWSMAX', 'TRUMP', 'PLAN', 0, '2025-09', 'filed', 'Planned to buy up to $5M of bitcoin and $TRUMP; FY2025 10-K shows $379,149 of crypto assets in total (split not disclosed)', 'NMAX1')
tie('CANARY', 'TRUMP', 'PLAN', 0, '2025-08-26', 'filed', 'Filed an S-1 for a spot $TRUMP ETF (S-1/A 2026-02-13); no fund launched', 'CANARY')
# -- MELANIA allegations
tie('KELSIER', 'MELANIA', 'ALLEG', 0, '2025-01-19', 'alleged', 'Alleged in the second amended complaint to have launched $MELANIA; Hayden Davis wrote "I\'m launching [the] Melania token tomorrow" (chat logs cited); insiders allegedly held about one-third of supply before launch', 'HUR',
    'Allegations, not findings. The complaint says Melania Trump\'s team did not know of the alleged fraud. Bubblemaps (2025-04-08) reported 50M MELANIA (~$30M) moved from community funds and partly sold.')
tie('METEORA', 'MELANIA', 'ALLEG', 0, '2025-01-19', 'alleged', 'Alleged in the second amended complaint to have run the $MELANIA launch with Kelsier through Meteora\'s deployer contracts', 'HUR', 'Allegations, not findings.')
# -- $TRUMP leaderboard holders
for r, u, w, cur, tw, nid in LB:
    node = nid or f'LB{r:02d}'
    att = {'SUN': ('onchain', 'DEC', "Attributed to Justin Sun by his own posts and Arkham/Nansen labels"), 'MEMECORE': ('onchain', 'FOR', 'MemeCore said so in its own posts; Nansen label'),
           'EV': ('press', 'DEC', 'Self-identified (@HardSnipe); Bubblemaps could not confirm'), 'HYPER': ('press', 'CTD', 'Hyperithm CEO Sangrok Oh, per the Straits Times and NYT'),
           'XIA': ('press', 'CCX', 'Sheldon Xia said he was in the top 25; rank inferred by ChainCatcher'), 'OGLE': ('press', 'DEC', 'Ogle told Decrypt he was #22')}.get(nid, ('onchain', 'LB', 'No public attribution of this wallet'))
    tie(node, 'TRUMP', 'HOLD', 0, '2025-05-12', att[0], f"Leaderboard #{r} '{u}' (wallet {w}): {cur:,.0f} $TRUMP held, {tw:,.0f} time-weighted at the 2025-05-12 cut-off. {att[2]}", 'LB' if nid is None else att[1])
tie('ODOM', 'TRUMP', 'HOLD', 0, '2025-05-21', 'press', 'Leaderboard #51 with about $2.09M of $TRUMP, pooled from holders who staked with the ODOM project (Solscan via Decrypt)', 'DEC')
for k, txt in [('WARWICK', 'Confirmed to Decrypt he qualified for the dinner'), ('KRONOS', 'Qualified; sent CIO Vincent Liu; six-figure holding per Liu'), ('DERIU', 'Said he qualified (Decrypt, WSJ)'),
               ('MORTEN', 'Qualified with a hedged position (said he spent about $1,200)'), ('ZIEL', 'Said on X he qualified; hedged'), ('PINTO', 'Said he qualified and doubled his holdings')]:
    tie(k, 'TRUMP', 'HOLD', 0, '2025-05-12', 'press', txt + ' (rank not published)', 'DEC')
tie('LB26', 'TRUMP', 'HOLD', 0, '2025-05-12', 'onchain', 'Remaining dinner qualifiers (ranks 26–220); the full ranked list was not recoverable (site is script-rendered; no archived copy with data)', 'LB', 'Reuters: the top 220 spent about $148M on $TRUMP; Fortune: 18 of the top 25 had used Binance; Bloomberg: 19 of 25 likely outside the U.S.')
REG = dict(built=NOW.isoformat(), sources={k: dict(url=v[0], date=v[1], note=v[2]) for k, v in S.items()}, vehicles=V, nodes=[dict(id=a, name=b, sub=c) for a, b, c in Y], existing=EX, ties=T, leaderboard=LB,
           confidence={'filed': 'filed or official (SEC, OGE, court filing by the party, the venture\'s own documents)', 'onchain': 'on-chain attributed (official leaderboard wallet; attribution by the holder or public Arkham/Nansen labels)', 'press': 'press-reported', 'alleged': 'allegation in a pending civil suit (not proven)'})
os.makedirs(f'{HERE}/registry', exist_ok=True); os.makedirs(f'{HERE}/evidence', exist_ok=True)
json.dump(REG, open(f'{HERE}/registry/crypto_entities_{D}.json', 'w'), indent=1, ensure_ascii=False)
NM = {v['id']: v['name'] for v in V}; NM.update({a: b for a, b, c in Y}); NM.update({k: v[1] for k, v in EX.items()})
with open(f'{HERE}/evidence/crypto_investors_{TS}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['from', 'to', 'tie', 'amount_usd_or_shares', 'date', 'confidence', 'basis', 'source_url', 'source_date', 'source_note', 'note'])
    for t in T:
        s = S[t['source']]
        w.writerow([NM[t['src']], NM[t['tgt']], t['ty'], t['amount'], t['date'], t['conf'], t['basis'], s[0], s[1], s[2], t['note']])
print('vehicles', len(V), 'new nodes', len(Y), 'ties', len(T), f'registry/crypto_entities_{D}.json', f'evidence/crypto_investors_{TS}.csv')
