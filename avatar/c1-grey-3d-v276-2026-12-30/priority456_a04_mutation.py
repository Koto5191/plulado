import csv
from pathlib import Path
r=Path(__file__).resolve().parent
files={'v258':'A04_STATUS_v258.md','v259':'A04_SOURCE_v259.md','v260':'A04_STATE_v260.md'}
texts={v:(r/f).read_text() for v,f in files.items()}
def state(t,item):
 t=t.lower()
 if item=='spec_terms_present':
  if 'spec_terms_present: source_confirmed' in t or 'spec_terms_present: source confirmed' in t:return 'source_confirmed'
  if 'two source items unconfirmed' in t:return 'unconfirmed'
 if item=='no_unverified_claimed_verified':
  if 'no_unverified_claimed_verified: source_unconfirmed' in t or 'no_unverified_claimed_verified: source unconfirmed' in t:return 'source_unconfirmed'
  if 'two source items unconfirmed' in t:return 'unconfirmed'
 if item=='a04_individual' and ('individual confirmation not completed' in t or 'individual: not completed' in t):return 'not_completed'
 if item=='separation' and ('separated' in t or ('a04 automatic:' in t and 'a04 individual:' in t)):return 'separated'
 return 'not_found'
expected={'spec_terms_present':['unconfirmed','source_confirmed','source_confirmed'],'no_unverified_claimed_verified':['unconfirmed','source_unconfirmed','source_unconfirmed'],'a04_individual':['not_completed']*3,'separation':['separated']*3}
rows=[]
for item,exp in expected.items():
 vals=[state(texts[v],item) for v in ['v258','v259','v260']]
 result='history_consistent' if vals==exp else 'mismatch'
 mutated=dict(texts);mutated['v260']=texts['v260'].replace('spec_terms_present: source_confirmed','two source items unconfirmed') if item=='spec_terms_present' else mutated['v260']+'\nmutated'
 # explicit mutation per item
 if item=='no_unverified_claimed_verified':mutated['v260']=texts['v260'].replace('no_unverified_claimed_verified: source_unconfirmed','no_unverified_claimed_verified: source confirmed')
 if item=='a04_individual':mutated['v260']=texts['v260'].replace('individual: not completed','individual confirmation completed')
 if item=='separation':mutated['v260']='A04 automatic only'
 mvals=[state(mutated[v],item) for v in ['v258','v259','v260']]
 mresult='history_consistent' if mvals==exp else 'mismatch'
 assert result=='history_consistent' and mresult=='mismatch',(item,vals,mvals)
 rows.append([item,*vals,'|'.join(exp),result,'|'.join(mvals),mresult,'v258-v259-v260 expected history'])
with open(r/'priority456-a04-mutation.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['item','v258','v259','v260','expected','result','mutated_values','mutated_result','judgment_scope']);w.writerows(rows)
(r/'A04_MUTATION_v263.md').write_text('# A04 mutation v263\n\nhistory_consistent compares all three parsed values to explicit expected history. Mutated copies only; originals unchanged. Each mutation gives mismatch. A04 individual not completed; A13 unresolved; formal adoption pending.\n\n'+'\n'.join('- '+', '.join(x) for x in rows)+'\n')
print('mutation mismatch confirmed')
