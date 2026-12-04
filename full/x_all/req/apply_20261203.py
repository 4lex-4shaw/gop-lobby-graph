import json,csv,datetime,shutil
R=json.load(open('req/review_20261203.json'))
ACC={
3:('shoutout','"I met with Jill Byers of the Texas General Land Office and Andrew Nehring of the Vogel Group" on a coastal monitoring program; same person (registrant The Vogel Group named in post); meeting; text'),
4:('shoutout','"I met with ... Andrew Conlin, Senior Advisor of Federal Government Affairs, at FirstEnergy" on permitting/electricity; same person (FirstEnergy Corp in-house lobbyist; employer named in post); meeting; text'),
9:('mention','"celebrating Nils\' 100th birthday alongside Secretary of Veterans Affairs Doug Collins"; same person (former Rep. Doug Collins GA-09, Dogwood Strategies lobbyist, VA Secretary); joint event; text'),
10:('mention','"celebrating Nils\' 100th birthday alongside Secretary of Veterans Affairs Doug Collins" (second copy of the post); same person (former Rep. Doug Collins GA-09, Dogwood Strategies lobbyist, VA Secretary); joint event; text'),
12:('shoutout','"Today, I met with @USTradeRep Ambassador Jamieson Greer" on Japan drug pricing; likely same person (USTR, ex-King & Spalding); meeting; text'),
13:('mention','"Thank you, @USTradeRep Jamieson Greer, for acting to address the flow of cheap foreign sugar"; likely same person (USTR, ex-King & Spalding); praise; text'),
23:('shoutout','presented "Kathy Metcalf with a congressional commendation" at the Chamber of Shipping of America Environmental Achievement Awards Dinner; same person (Chamber of Shipping of America lobbyist; organization named in post); honor; text'),
}
NR={
0:'same person (Chris LaCivita, Trump adviser; Checkmate Government Relations filer) in critical commentary on WSJ vape report; no relationship evidence',
7:'bill title only ("Charlotte Woodward Act"); likely named for the NDSS advocate, but the post shows no interaction',
8:'bill title only ("Charlotte Woodward Organ Transplant Discrimination Prevention Act"); likely named for the NDSS advocate, but the post shows no interaction',
}
REJ={
1:'identity not confirmed: New Dem Freshman Leadership Representative-elect Adrian Boafo; post gives no link to the Oracle in-house lobbyist (consistent with 2026-11-21 decision)',
2:'namesake: Supreme Court Second Amendment attorney Peter Patterson, not the Toyota Motor North America in-house lobbyist',
5:'namesake: Punchbowl News health-care reporter Peter Sullivan, not the FGS Global lobbyist',
6:'false match: matched string is Rep. Jim Jordan (member of Congress), not the Green Mountain Strategies lobbyist',
11:'false match: James Webb Space Telescope',
14:'false match: "this bill sells all of them out", not a person name',
15:'not shown to be same person: Lauderdale County (MS) Circuit Clerk and former state senator Jeff Tate; no link to the ArentFox Schiff LD-203 filer',
24:'namesake: Washington Gov. Bob Ferguson, not the Hawksbill Group lobbyist',
25:'not shown to be same person: late Manhattan University teacher/mentor Stephen Kaplan of the Bronx; no link to the Kaplan Kirsch LD-203 filer',
}
for i,r in enumerate(R):
  if r['matched']=='Justice Department': REJ[i]='false match: "Justice Department" is a parsing artifact (agency name in a covered-position field), not a person'
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
rows=[];miss=[]
for i,r in enumerate(R):
  p=r['post_id']; pid=r['person_ids']
  if i in ACC: rows.append([now,p,pid,'accept',ACC[i][0],ACC[i][1]])
  elif i in NR: rows.append([now,p,pid,'accept','not_relationship',NR[i]])
  elif i in REJ: rows.append([now,p,pid,'reject','',REJ[i]])
  else: miss.append(i)
print('rows',len(rows),'acc',sum(1 for x in rows if x[3]=='accept' and x[4]!='not_relationship'),'nr',sum(1 for x in rows if x[4]=='not_relationship'),'rej',sum(1 for x in rows if x[3]=='reject'),'miss',miss)
if not miss:
  fn='review_decisions.csv'; shutil.copy(fn,'review_decisions.prev_'+datetime.datetime.now().strftime('%Y%m%d_%H%M')+'.csv')
  with open(fn,'a',newline='') as f: csv.writer(f).writerows(rows)
  open('req/decisions_20261203.txt','w').write(''.join('|'.join([x[1],x[2],x[3],x[4],x[5]])+'\n' for x in rows))
  print('written')
