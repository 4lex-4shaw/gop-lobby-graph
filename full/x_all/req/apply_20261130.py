import json,csv,datetime,shutil
R=json.load(open('req/review_20261130.json'))
ACC={
0:('shoutout','"spend time on my podcast with Brandon Arnold from @NTU"; LD-2 confirms NATIONAL TAXPAYERS UNION; podcast guest; text'),
3:('shoutout','"Biggs Idea? Podcast is Live with Jon Schweppe"; likely same person (American Principles Project in-house lobbyist per LD-2); podcast guest; text'),
7:('shoutout','congratulates former Rep. Tony Cardenas on CHCI Legacy Award at gala; same person (former member, Bravo Strategy Group); event; text'),
8:('shoutout','thanks special guest "Congressman Tony Cardenas" at campaign event; same person (former member, Bravo Strategy Group); campaign support; text'),
14:('shoutout','roundtable "joined by Mini Timmaraju, CEO of Repro Freedom for All"; LD-2 confirms REPRODUCTIVE FREEDOM FOR ALL; joint event; text'),
55:('mention','quotes "Brandon Arnold, Executive Vice President at National Taxpayers Union" praising Sen. Paul; LD-2 confirms NTU; text'),
70:('shoutout','mourns "ex congresista Lincoln Diaz-Balart, mi colega y querido amigo"; same person (former member, Western Hemisphere Strategies); friend; text'),
71:('mention','praises "Former Colorado Springs mayor John Suthers"; same person (former U.S. Attorney for Colorado, Brownstein); text'),
72:('mention','"Mark Cruz is the right man to lead Indian Health Service"; same person (Klamath, former PDAS Indian Affairs, Gallatin Public Affairs); nomination support; text'),
89:('shoutout','joint climate event with "@CCANActionFund\'s Quentin Scott"; LD-2 confirms CCAN ACTION FUND; joint event; text'),
91:('shoutout','telephone town hall: "Thanks to Nikki McKinney from @DemocracyFwd"; LD-2 confirms DEMOCRACY FORWARD; joint event; text'),
95:('mention','quoted report: "Suozzi and former Rep. Peter King previously worked across the aisle"; same person (former member, Eckert Seamans); text'),
96:('shoutout','"meet with EPA Region 2 ... Chief of Staff Vanessa Martins"; likely same person (LD-2 covered position Chief of Staff; Syndicate Strategies 2026); meeting; text'),
100:('shoutout','"Thanks to Aaron Dorr of @MOFirearms2A for stopping by our Campaign office kickoff"; likely same person (Dorr gun-rights groups; LD-2 American Firearms Association); campaign event; text'),
101:('mention','shares "Aaron Dorr on @NewstalkSTL"; likely same person (American Firearms Association in-house lobbyist); text'),
107:('shoutout','Speaker endorsement: "Mike Beltran is a proven America First patriot ... As an attorney"; likely same person (Beltran Litigation P.A., former FL state rep); endorsement; text'),
108:('mention','"CONGRATULATIONS Mike Beltran! I look forward to working with you"; likely same person (Beltran Litigation P.A.); primary win congratulations; text'),
}
NR={}
for i in list(range(20,23))+[24,26]: NR[i]='same person (former DHS Secretary Jeh Johnson, Paul Weiss) cited in border-policy commentary; no relationship evidence'
for i in [25]+list(range(27,55)): NR[i]='same person (former AG Bill Barr, Torridon Law) cited/criticized in political commentary; no relationship evidence'
for i in range(79,87): NR[i]='same person (La. Treasurer and former Rep. John Fleming, McKeon Group); Senate primary attacks; no relationship evidence'
NR[87]='same person (John Fleming, McKeon Group); attack on his campaign ad; no relationship evidence'
for i in (97,98,99): NR[i]='same person (Martin O\'Malley, SSA nominee/Liberty Partners Group); criticism; no relationship evidence'
REJ={1:'false match: fugitive "Jose Roberto Rodriguez-Urbina", not the lobbyist',
2:'false match: murder suspect "Juan Carlos Garcia Rodriguez", not the lobbyist',
4:'namesake: Oklahoma Health Commissioner Keith Reed, not the Air Force Sergeants Association lobbyist',
5:'namesake: Delaware State Rep. Bill Carson, not the AMAC Action lobbyist',
6:'namesake: Delaware State Rep. Bill Carson, not the AMAC Action lobbyist',
9:'namesake: Mountain View local official/host, not shown to be the McAllister & Quinn lobbyist',
10:'namesake: LA City Councilmember Monica Rodriguez, not the Alston & Bird lobbyist',
11:'namesake: LA City Councilmember Monica Rodriguez, not the Alston & Bird lobbyist',
12:'namesake: LA City Councilmember Monica Rodriguez, not the Alston & Bird lobbyist',
13:'namesake: Shelter Island Town Board candidate Tom Cronin, not the University of New Hampshire lobbyist',
15:'namesake: Peanuts creator Charles Schulz, not the lobbyist',16:'namesake: Peanuts creator Charles Schulz, not the lobbyist',
17:'false match: "Robert Boyd Rhoades" (convicted murderer), not the lobbyist',
18:'namesake: Bakersfield Police Chief Greg Terry, not the City of Ruston consultant lobbyist',
19:'not shown to be same person: Del. Candi King at local event; no text link to Care Action Now lobbying',
23:'identity not established; post denies working with Mark Harmon; no relationship evidence',
56:'false match: Lisa Frank brand, not the lobbyist',57:'false match: Lisa Frank brand, not the lobbyist',
58:'namesake: fictional James Bond, not the Bond & Associates lobbyist',59:'namesake: fictional James Bond, not the Bond & Associates lobbyist',
60:'namesake: fictional James Bond, not the Bond & Associates lobbyist',62:'namesake: fictional James Bond, not the Bond & Associates lobbyist',
61:'not shown to be same person: James Bond of Living Classrooms Foundation; no link to Bond & Associates',
63:'namesake: Medina MN Mayor Kathleen Martin, not the Assurant lobbyist',
64:'namesake: Michigan State Rep. Jamie Thompson, not the charter-schools lobbyist',65:'namesake: Michigan State Rep. Jamie Thompson, not the charter-schools lobbyist',
66:'namesake: Michigan State Rep. Jamie Thompson, not the charter-schools lobbyist',67:'namesake: Michigan State Rep. Jamie Thompson, not the charter-schools lobbyist',
68:'namesake: Fox News reporter Morgan Phillips, not the Brownstein lobbyist',
69:'namesake: podcaster Dave Rubin (Rubin Report), not the lobbyist',
73:'namesake: FTC Chairman Andrew Ferguson, not the AI Policy Network lobbyist',74:'namesake: FTC nominee Andrew Ferguson, not the AI Policy Network lobbyist',
75:'not shown to be same person: Floral Park assistant fire chief Kevin Fogarty',
76:'not shown to be same person: NH Supreme Court discussion host Megan Carpenter; no link to Opera America',
77:'false match: Charleston shooting victim name list, not the lobbyist',
78:'namesake: Phoenix council candidate Carlos Garcia, not the lobbyist',
88:'namesake: late former Flagstaff Mayor Paul Babbitt, not the Holland & Hart lobbyist',
90:'namesake: Chris Snow (died of ALS), not the lobbyist',
92:'not shown to be same person: Pittsford Town Board candidate Michael Arcuri; no evidence he is former Rep. Arcuri (Arcuri Ward)',
93:'not shown to be same person: Pittsford Town Board candidate Michael Arcuri; no evidence he is former Rep. Arcuri (Arcuri Ward)',
94:'namesake: Enfield NH resident Doug Smith, not shown to be any matched lobbyist',
102:'not shown to be same person: Alana Petersen praised as organizer; no link to Petersen Group',
103:'not shown to be same person: Virginia Del. Karrie Delaney; no text link to RAINN lobbying',
104:'namesake: WDEF News employee Chris Hull, not the Brownstein lobbyist',
105:'false match: "Justice Jackson notes", not a person name',
106:'not shown to be same person: PA GOP National Committeeman Andy Reilly; no text link to GSL Federal Strategies',
}
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
rows=[];miss=[]
for i,r in enumerate(R):
  p=r['post_id']; pid=r['person_ids']
  if i==100 or i==101: pid='117506'
  if i==95: pid=[x for x,n in zip(r['person_ids'].split('|'),r['person_names'].split('|')) if n=='PETER KING'][0]
  if i in ACC: rows.append([now,p,pid,'accept',ACC[i][0],ACC[i][1]])
  elif i in NR: rows.append([now,p,pid,'accept','not_relationship',NR[i]])
  elif i in REJ: rows.append([now,p,pid,'reject','',REJ[i]])
  else: miss.append(i)
print('rows',len(rows),'acc',sum(1 for x in rows if x[3]=='accept' and x[4]!='not_relationship'),'nr',sum(1 for x in rows if x[4]=='not_relationship'),'rej',sum(1 for x in rows if x[3]=='reject'),'miss',miss)
if not miss:
  fn='review_decisions.csv'; shutil.copy(fn,'review_decisions.prev_'+datetime.datetime.now().strftime('%Y%m%d_%H%M')+'.csv')
  with open(fn,'a',newline='') as f: csv.writer(f).writerows(rows)
  open('req/decisions_20261130.txt','w').write(''.join('|'.join([x[1],x[2],x[3],x[4],x[5]])+'\n' for x in rows))
  print('written')
