import json,csv,datetime,shutil
R=json.load(open('req/review_20261202.json'))
ACC={
4:('shoutout','"Thanks to the Mesa Republican Women, Sheriff Mark Lamb, Art del Cueto, Mesa Mayor Mark Freeman, and George Khalaf" for border-security forum; likely same person (First Day PR, Phoenix; AZ conservative activist; LD-203 filer); joint event; text'),
5:('shoutout','"Thanks to ... George Khalaf for participating" in Mesa Republican Women border-security forum; likely same person (First Day PR, Phoenix; LD-203 filer); joint event; text'),
6:('shoutout','"Thanks to ... George Khalaf for participating" in Mesa Republican Women border-security forum (repost); likely same person (First Day PR, Phoenix; LD-203 filer); joint event; text'),
185:('shoutout','grateful for "the endorsement of a true national fighter for parental rights and the home school community. Thank you, Michael [Farris]"; same person (HSLDA founder; HSLDA LD-203 filer); endorsement; text'),
}
NR={}
REJ={
0:'namesake: ASU coach Molly Miller, not the BASF lobbyist',
1:'namesake: actress Pamela Anderson, not the Ashurst Perkins Coie lobbyist',
2:'namesake: Orange County Sheriff Don Barnes, not the D.C. law-office lobbyist (Law Offices of Donald A. Barnes)',
3:'not shown to be same person: Berks County GOP event; no link to the Miller & Chevalier lobbyist',
7:'false match: Somali President Hassan Sheikh Mohamud, not the Earhart Turner lobbyist',
181:'not shown to be same person: NJ Democratic Chairman LeRoy Jones Jr.; no source links him to The Jones Company LLC filer',
182:'not shown to be same person: NJ Democratic Chairman LeRoy Jones Jr.; no source links him to The Jones Company LLC filer',
183:'not shown to be same person: NJ Democratic Chairman LeRoy Jones Jr.; no source links him to The Jones Company LLC filer',
184:'not shown to be same person: NJ Democratic Chairman LeRoy Jones Jr.; no source links him to The Jones Company LLC filer',
186:'not shown to be same person: Turlock walking partner Mike Lynch; no link to the NATOA lobbyist',
187:'not shown to be same person: Turlock walking partner Mike Lynch; no link to the NATOA lobbyist',
188:'namesake: Washington Gov. Bob Ferguson, not the Hawksbill Group lobbyist',
189:'namesake: Virginia House of Delegates candidate Sara Ratcliffe, not the Illinois Frontline Public Strategies lobbyist',
190:'namesake: former Iowa State Rep. Tom Sands, not the Grant Consulting Group filer (a retired Michigan State Police officer)',
191:'namesake: former Michigan House Speaker Tom Leonard (Plunkett Cooney), not the Calista Corporation filer (Thom Aparuk Leonard)',
192:'namesake: former Michigan House Speaker Tom Leonard (Plunkett Cooney), not the Calista Corporation filer (Thom Aparuk Leonard)',
193:'namesake: former Michigan House Speaker Tom Leonard (Plunkett Cooney), not the Calista Corporation filer (Thom Aparuk Leonard)',
194:'namesake: former Michigan House Speaker Tom Leonard (Plunkett Cooney), not the Calista Corporation filer (Thom Aparuk Leonard)',
}
for i,r in enumerate(R):
  if r['matched']=='Justice Department': REJ[i]='false match: "Justice Department" is a parsing artifact (agency name in a covered-position field), not a person'
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
rows=[];miss=[]
for i,r in enumerate(R):
  p=r['post_id']; pid=r['person_ids']
  if i==185: pid='50877'
  if i in ACC: rows.append([now,p,pid,'accept',ACC[i][0],ACC[i][1]])
  elif i in NR: rows.append([now,p,pid,'accept','not_relationship',NR[i]])
  elif i in REJ: rows.append([now,p,pid,'reject','',REJ[i]])
  else: miss.append(i)
print('rows',len(rows),'acc',sum(1 for x in rows if x[3]=='accept' and x[4]!='not_relationship'),'rej',sum(1 for x in rows if x[3]=='reject'),'miss',miss)
if not miss:
  fn='review_decisions.csv'; shutil.copy(fn,'review_decisions.prev_'+datetime.datetime.now().strftime('%Y%m%d_%H%M')+'.csv')
  with open(fn,'a',newline='') as f: csv.writer(f).writerows(rows)
  open('req/decisions_20261202.txt','w').write(''.join('|'.join([x[1],x[2],x[3],x[4],x[5]])+'\n' for x in rows))
  print('written')
