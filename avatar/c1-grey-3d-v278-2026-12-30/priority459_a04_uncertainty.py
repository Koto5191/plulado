import csv
from pathlib import Path
r=Path(__file__).resolve().parent
def read(name):
 with open(r/name,newline='') as f:return list(csv.DictReader(f))
mut=read('priority456-a04-mutation.csv');ext=read('priority457-a04-extract.csv');fp=read('priority458-a04-falsepositive.csv')
assert len(mut)==4 and len(ext)==16 and len(fp)==20
rows=[]
# meanings, grounded in extractor implementation (substring checks, normal value checked first)
rows.append(['meaning','match','extractor returned the expected value','does not prove the whole text is consistent, on-topic, or free of contradictory statements','string presence only'])
rows.append(['meaning','mismatch','extractor returned a different recognized value','does not by itself prove the record state changed; unrelated text can produce it','string presence only'])
rows.append(['meaning','not_found','extractor recognized no value','does not prove absence of a state; unrecognized phrasing also gives not_found','string presence only'])
rows.append(['meaning','history_consistent','three extracted values equal explicit expected history','does not prove source records are correct or complete','extracted values only'])
# confirmed behaviours from v263-v265 actual rows
rows.append(['behaviour','v263 mutation detection',f"{sum(x['mutated_result']=='mismatch' for x in mut)}/4 mutated copies gave mismatch",'in-memory copies; some mutations extracted not_found','priority456-a04-mutation.csv'])
rows.append(['behaviour','v264 normal cases',f"{sum(x['result']=='match' for x in ext if x['case']=='normal')}/4 match",'copy-file read-back','priority457-a04-extract.csv'])
rows.append(['behaviour','v264 different cases',', '.join(f"{x['item']}={x['result']}" for x in ext if x['case']=='different'),'only spec_terms_present recognized as mismatch','priority457-a04-extract.csv'])
rows.append(['behaviour','v264 missing/ambiguous',f"{sum(x['result']=='not_found' for x in ext if x['case'] in ('missing','ambiguous'))}/8 not_found",'missing and ambiguous are indistinguishable','priority457-a04-extract.csv'])
rows.append(['behaviour','v265 recognizable different',', '.join(f"{x['item']}={x['result']}" for x in fp if x['case']=='recognizable_different'),'a04_individual and separation have no recognizable different value','priority458-a04-falsepositive.csv'])
rows.append(['behaviour','v265 coexistence/contradiction masking',f"{sum(x['result']=='match' for x in fp if x['case'].startswith('coexist') or x['case']=='contradictory')}/12 match",'different/contradictory statement is hidden; match does not mean no contradiction','priority458-a04-falsepositive.csv'])
for x in fp:
 if x['case']=='unrelated_context':
  rows.append(['false_detection_example',x['item'],f"extracted={x['extracted']} result={x['result']}",'unrelated text extracted as record state; extracted result is not a source-record fact',x['input_text']])
# separation of extracted result vs source-record fact
rows.append(['separation','extracted result','value returned by substring extractor','not a fact about the source record by itself','extractor output'])
rows.append(['separation','source-record fact','what v258/v259/v260 records themselves state, read directly','requires reading the records, not only extractor output','A04_STATUS_v258.md / A04_SOURCE_v259.md / A04_STATE_v260.md'])
rows.append(['unconfirmed','a04_individual','individual confirmation not completed','not passed','record state'])
rows.append(['unconfirmed','no_unverified_claimed_verified','source_unconfirmed','not source-confirmed','record state'])
rows.append(['unconfirmed','a13_labels','seven label mismatches unresolved','neither label declared correct; formal adoption pending','record state'])
with open(r/'priority459-a04-uncertainty.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['category','subject','confirmed_behaviour_or_meaning','remaining_uncertainty','evidence']);w.writerows(rows)
(r/'A04_UNCERTAINTY_v266.md').write_text('# A04 uncertainty v266\n\nInventory of v263-v265 extractor behaviour and remaining uncertainty. The extractor checks substring presence, not meaning or topic. match means the extractor returned the expected value; it does not guarantee whole-text consistency or absence of contradiction. mismatch means a different recognized value was returned; unrelated text can produce it. not_found means no recognized value; missing, ambiguous, and unrecognized phrasing are indistinguishable. Coexisting or contradictory different statements are masked by the normal value. Unrelated trigger text is extracted as record state. Extracted results and source-record facts are recorded in separate rows. Extractor unchanged; originals unchanged. A04 individual not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.\n\n'+'\n'.join('- '+', '.join(x) for x in rows)+'\n')
print('uncertainty inventory recorded',len(rows))
