import json,csv,datetime,shutil
R=json.load(open('req/review_20261128.json'))
DC='same person (former Rep. Doug Collins GA-09, Dogwood Strategies lobbyist, VA Secretary from Feb 2025)'
ACC={
0:('shoutout','"Live with FAIR Executive Director Julie Kirchner" on Biggs podcast; same person (FAIR in-house lobbyist; FAIR hearing witness record); podcast guest; text'),
1:('shoutout','"talking with Julie Kirchner, @FAIRImmigration\'s Executive Director" in-studio podcast; same person (FAIR in-house lobbyist); podcast; text'),
2:('shoutout','"I sat down with Todd Snitchler on the @EPSANews Energy Solutions Podcast"; same person (EPSA President/CEO, in-house lobbyist); podcast; text'),
10:('shoutout','"Thank you to Nancy Zirkin for having us" (Bethesda campaign event, with Hoyer); likely same person (Nancy Zirkin self-registrant, former Leadership Conference); campaign host; text'),
14:('shoutout','"Joined ... former Rep Max Rose ... at VoteVets reception"; same person (former Rep. Max Rose, Pontis Partners); event together; text'),
15:('mention','"Bravo Secretary Doug Collins!"; '+DC+'; praise, text'),
16:('shoutout','thanks "VA Secretary Doug Collins" at Chesapeake VA clinic opening; '+DC+'; official event'),
17:('mention','quotes "Doug Collins" on VA benefits; '+DC+'; text'),
18:('mention','"Doug Collins was just confirmed to serve as our new Secretary of Veterans Affairs"; '+DC+'; text'),
19:('mention','"Doug Collins is a class act ... should be confirmed swiftly"; '+DC+'; praise'),
20:('shoutout','"hosting a telephone town hall with @SecVetAffairs Doug Collins"; '+DC+'; joint event'),
21:('shoutout','"Proud of my colleague and friend @SecVetAffairs Doug Collins ... We discussed key #NY21 veteran issues"; '+DC+'; friend + meeting; text + photo'),
22:('mention','"Proud to Confirm Doug Collins as U.S. Secretary of Veterans Affairs"; '+DC+'; confirmation vote'),
23:('shoutout','statement "on his meeting with former U.S. Congressman Doug Collins, the nominee"; '+DC+'; meeting'),
24:('shoutout','"honor to welcome VA Secretary Doug Collins to Colorado to meet with #CO08 veterans"; '+DC+'; joint event'),
25:('mention','"Great work by @SecVetAffairs Doug Collins"; '+DC+'; praise'),
26:('shoutout','"Enjoyed meeting with VA Secretary Doug Collins"; '+DC+'; meeting'),
27:('mention','"Thank you ... @SecVetAffairs Doug Collins for your efforts"; '+DC+'; praise'),
28:('shoutout','"honored to visit Indianapolis\' Roudebush VA Medical Center with VA Secretary Doug Collins"; '+DC+'; joint visit'),
29:('mention','"Secretary Doug Collins and President @realDonaldTrump are committed to making the VA the best"; '+DC+'; praise'),
30:('mention','quotes "@SecVetAffairs Doug Collins" on VA staffing; '+DC+'; text'),
31:('mention','"learn more about the nominee for the next VA Secretary, Congressman Doug Collins"; '+DC+'; text'),
32:('mention','"Doug Collins is one of the best!" (Oct 2024, pre-nomination); likely '+DC+'; praise'),
}
NR={i:'political commentary attacking Wayne LaPierre/NRA (same person, NRA in-house lobbyist); no relationship evidence' for i in (4,5,6,7,8)}
NR.update({i:'opposition to Gigi Sohn FCC nomination (same person, G Squared Strategies); no relationship evidence' for i in (44,45,46,47,48)})
REJ={3:'namesake: actress Anna May Wong (AAPI heritage post), not the Carlough Solutions lobbyist',
9:'namesake: The Atlantic editor Jeffrey Goldberg (Signal chat story), not the lobbyist',
11:'@wvgovernor is Gov. Morrisey\'s office, not Sen. Justice; not a member post',
12:'@wvgovernor is Gov. Morrisey\'s office, not Sen. Justice; not a member post',
13:'namesake: Dilworth MN Mayor Chad Olson (Honor Flight), not shown to be the lobbyist',
33:'not shown to be same person: Rise founder/astronaut Amanda Nguyen; no LD-2 link to the in-house lobbyist of that name',
34:'not shown to be same person: former Pueblo County Commissioner Terry Hart; no LD-2 link to in-house lobbyist Terrence Hart',
35:'false match: "will Scott Baugh" (verb + candidate name), not lobbyist Will Scott',
36:'namesake: SC county sheriff Lee Foster (endorsement), not the in-house lobbyist',
37:'namesake: SC county sheriff Lee Foster (endorsement), not the in-house lobbyist',
38:'false match: Spanish "Vanessa le ayudamos" (child patient), not lobbyist Vanessa Le',
39:'namesake: WJTV reporter Byron Brown, not the Crowell & Moring lobbyist',
40:'not shown to be same person: former NH Governor John Lynch; no evidence he is the Flagship Government Relations lobbyist',
41:'not shown to be same person: Hopkinton host John Lynch (former NH Governor); no link to the Flagship Government Relations lobbyist',
42:'not shown to be same person: former NH Governor John Lynch; no evidence he is the Flagship Government Relations lobbyist',
43:'not shown to be same person: former NH Governor John Lynch; no evidence he is the Flagship Government Relations lobbyist'}
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
rows=[];miss=[]
for i,r in enumerate(R):
  p=r['post_id']; pid=r['person_ids']
  if i in ACC: rows.append([now,p,pid,'accept',ACC[i][0],ACC[i][1]])
  elif i in NR: rows.append([now,p,pid,'accept','not_relationship',NR[i]])
  elif i in REJ: rows.append([now,p,pid,'reject','',REJ[i]])
  else: miss.append(i)
print('rows',len(rows),'acc',sum(1 for x in rows if x[3]=='accept' and x[4]!='not_relationship'),'miss',miss)
if not miss:
  fn='review_decisions.csv'; shutil.copy(fn,'review_decisions.prev_'+datetime.datetime.now().strftime('%Y%m%d_%H%M')+'.csv')
  with open(fn,'a',newline='') as f: csv.writer(f).writerows(rows)
  open('req/decisions_20261128.txt','w').write(''.join('|'.join([x[1],x[2],x[3],x[4],x[5]])+'\n' for x in rows))
  print('written')
