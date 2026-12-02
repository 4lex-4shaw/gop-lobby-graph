import json,csv,datetime,shutil
R=json.load(open('req/review_20261201.json'))
ACC={
0:('shoutout','"podcast is live with Congressman Bob Good"; same person (former Rep. Bob Good, Bob Good LLC); podcast guest; text'),
1:('shoutout','"podcast is live with ... Rep. Bob Good (R-VA)"; same person (former Rep. Bob Good, Bob Good LLC); podcast guest; text'),
5:('mention','"Bob Good = based"; same person (former Rep. Bob Good, Bob Good LLC); praise; text'),
6:('shoutout','"I wholeheartedly support Bob Good"; same person (former Rep. Bob Good, Bob Good LLC); endorsement; text'),
13:('shoutout','"I enjoyed going on the Good for America podcast with Bob Good"; same person (former Rep. Bob Good, Bob Good LLC); podcast guest; text'),
2:('shoutout','thanks "@TebowFoundation @TimTebow & Camille Cooper" for advocacy, plans legislation; likely same person (Tebow Foundation government affairs; LD-203 filer); policy advocacy; text'),
25:('shoutout','Speaker endorsement: "Mike LiPetri ... As a former Assemblyman and attorney"; likely same person (former NY Assemblyman, Park Strategies); endorsement; text'),
26:('mention','"Congratulations, Mike LiPetri! #NY03"; likely same person (former NY Assemblyman, Park Strategies); primary congratulations; text'),
40:('shoutout','"joined our entire Republican ticket, Governors Glenn Youngkin, Bob McDonnell"; same person (former Gov. Bob McDonnell, The McDonnell Group); joint campaign event; text'),
41:('shoutout','"honored former Governor Bob McDonnell ... 72nd First Citizen of Virginia Beach"; same person (The McDonnell Group); event; text'),
42:('shoutout','"honored to have the endorsement of former Governor Bob McDonnell"; same person (The McDonnell Group); endorsement; text'),
43:('mention','campaign hire "10 years ... with Rep GK Butterfield"; same person (former Rep. G.K. Butterfield, McGuireWoods Consulting), predecessor in NC-01; text'),
50:('shoutout','remarks: "thank you to former Secretary of Transportation Rodney Slater for being here"; likely same person (LD-203 filer, D lean); event; text'),
52:('shoutout','"my longtime good friend Chairman Anthony Simon and the entire @smartunionworks for their endorsement"; likely same person (SMART-TD; LD-203 filer); friend/endorsement; text'),
53:('shoutout','endorsement quote from SMART transportation workers chair (Anthony Simon); likely same person (SMART-TD; LD-203 filer); endorsement; text'),
62:('shoutout','"Great to welcome @USTradeRep Jamieson Greer ... to the Iowa State Fair"; likely same person (former King & Spalding trade lobbyist, now USTR); joint event; text'),
63:('mention','"Jamieson Greer will be that advocate"; nomination support; likely same person (former King & Spalding, now USTR); text'),
64:('mention','"Jamieson Greer is an extraordinary choice" for USTR; nomination support; likely same person; text'),
65:('shoutout','Ways and Means hearing with USTR Jamieson Greer; likely same person (former King & Spalding); hearing witness; text'),
66:('shoutout','Ways and Means hearing with USTR Jamieson Greer (duplicate text post); likely same person; hearing witness; text'),
67:('shoutout','Appropriations hearing: "I asked U.S. Trade Representative Jamieson Greer"; likely same person; hearing witness; text'),
68:('shoutout','Appropriations hearing with USTR Jamieson Greer; likely same person; hearing witness; text'),
69:('shoutout','McConnell statement "on his meeting with Jamieson Greer", USTR nominee; likely same person; meeting; text'),
70:('mention','"Jamieson Greer will work diligently ... look forward to his quick confirmation"; nomination support; likely same person; text'),
71:('mention','praises investigation "led by @POTUS and @USTradeRep Jamieson Greer"; likely same person; text'),
75:('shoutout','"I applaud my friend Bryan Leib and CASEPAC"; likely same person (CASEPAC; LD-203 filer); friend; text'),
76:('shoutout','op-ed "by Abe Hamadeh and Bryan Leib"; likely same person (CASEPAC; LD-203 filer); co-authored op-ed; text'),
}
NR={}
for i in [4,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23]: NR[i]='same person (Rep./former Rep. Bob Good, Bob Good LLC) in primary attacks, satire or vote commentary; no relationship evidence'
for i in [32,33,34,35,36,37,38]: NR[i]='same person (former Gov. Bob McDonnell, The McDonnell Group) cited in Jack Smith/DOJ commentary; no relationship evidence'
NR[73]='same person (Jamieson Greer) in confirmation-vote statement; no relationship evidence'
REJ={
3:'namesake: First Lady Catherine Johnson of New Hope Missionary Baptist Church, not the Skookum Educational Programs lobbyist',
24:'namesake: Martin County Sheriff William Snyder, not the Leavitt Partners lobbyist',
27:'false match: "Bill Riley Talent" stage at Iowa fairs, not the lobbyist',
28:'false match: insulin advocate Nicole Smith-Holt, not the Miller & Wenhold lobbyist',29:'false match: insulin advocate Nicole Smith-Holt, not the Miller & Wenhold lobbyist',
30:'false match: insulin advocate Nicole Smith-Holt, not the Miller & Wenhold lobbyist',31:'false match: insulin advocate Nicole Smith-Holt, not the Miller & Wenhold lobbyist',
39:'namesake: Col. Adam Carlson, 185th Air Refueling Wing commander, not shown to be the lobbyist',
44:'namesake: Georgia State Rep. John Corbett, not the Capitol Counsel lobbyist',
45:'false match: James Webb Space Telescope',46:'false match: James Webb Space Telescope',47:'false match: James Webb Space Telescope',
48:'namesake: federal prosecutor/U.S. Attorney nominee Ernest Gonzalez, not shown to be the EMC Strategy Group lobbyist',
49:'namesake: federal prosecutor/U.S. Attorney nominee Ernest Gonzalez, not shown to be the EMC Strategy Group lobbyist',
51:'matched person is now a sitting member (Rep. Mike Haridopolos, FL-08); pre-Congress endorsement by future member, outside lobbyist-member scope',
54:'namesake: segregationist Gov. George Wallace',55:'namesake: segregationist Gov. George Wallace',56:'namesake: segregationist Gov. George Wallace',
57:'namesake: segregationist Gov. George Wallace',58:'namesake: segregationist Gov. George Wallace',59:'namesake: segregationist Gov. George Wallace',60:'namesake: segregationist Gov. George Wallace',
61:'not shown to be same person: Warrick County GOP Chairman Michael Griffin',
72:'not shown to be same person: David Robbins of Upper Cumberland Federal Credit Union; no LD-2 link',
74:'false match: "bill sells out", not a person name',
}
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
rows=[];miss=[]
for i,r in enumerate(R):
  p=r['post_id']; pid=r['person_ids']
  if i==50 or i==52 or i==53: pid=pid.split('|')[0]
  if i in ACC: rows.append([now,p,pid,'accept',ACC[i][0],ACC[i][1]])
  elif i in NR: rows.append([now,p,pid,'accept','not_relationship',NR[i]])
  elif i in REJ: rows.append([now,p,pid,'reject','',REJ[i]])
  else: miss.append(i)
print('rows',len(rows),'acc',sum(1 for x in rows if x[3]=='accept' and x[4]!='not_relationship'),'nr',sum(1 for x in rows if x[4]=='not_relationship'),'rej',sum(1 for x in rows if x[3]=='reject'),'miss',miss)
if not miss:
  fn='review_decisions.csv'; shutil.copy(fn,'review_decisions.prev_'+datetime.datetime.now().strftime('%Y%m%d_%H%M')+'.csv')
  with open(fn,'a',newline='') as f: csv.writer(f).writerows(rows)
  open('req/decisions_20261201.txt','w').write(''.join('|'.join([x[1],x[2],x[3],x[4],x[5]])+'\n' for x in rows))
  print('written')
