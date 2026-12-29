import csv,re
from pathlib import Path
r=Path(__file__).resolve().parent
texts={v:(r/f).read_text() for v,f in [('v258','A04_STATUS_v258.md'),('v259','A04_SOURCE_v259.md'),('v260','A04_STATE_v260.md')]}
def state(v,item):
 t=texts[v].lower()
 if item=='spec_terms_present':
  if 'spec_terms_present: source_confirmed' in t or 'spec_terms_present: source confirmed' in t:return 'source_confirmed'
  if 'two source items unconfirmed' in t:return 'unconfirmed'
 if item=='no_unverified_claimed_verified':
  if 'no_unverified_claimed_verified: source_unconfirmed' in t or 'no_unverified_claimed_verified: source unconfirmed' in t:return 'source_unconfirmed'
  if 'two source items unconfirmed' in t:return 'unconfirmed'
 if item=='a04_individual':
  if 'individual confirmation not completed' in t or 'individual: not completed' in t:return 'not_completed'
 if item=='separation':
  if 'separated' in t or ('a04 automatic:' in t and 'a04 individual:' in t):return 'separated'
 return 'not_found'
rows=[]
for item in ['spec_terms_present','no_unverified_claimed_verified','a04_individual','separation']:
 vals=[state(v,item) for v in ['v258','v259','v260']]
 assert 'not_found' not in vals,(item,vals)
 result='history_consistent' if vals[1]==vals[2] else 'mismatch'
 rows.append([item,*vals,result,'A04_STATUS_v258.md;A04_SOURCE_v259.md;A04_STATE_v260.md'])
summ=(r/'AUDIT_SUMMARY.md').read_text();head=summ.splitlines()[0]
rows.append(['audit_summary_heading',head,head,head,'recorded_mismatch_not_overwritten','AUDIT_SUMMARY.md'])
rows.append(['priority454_fixed_values','fixed','fixed','fixed','distinguished_from_v262_real_compare','priority454_a04_compare.py'])
with open(r/'priority455-a04-realcompare.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['item','v258','v259','v260','result','source_files']);w.writerows(rows)
(r/'A04_REALCOMPARE_v262.md').write_text('# A04 real compare v262\n\nValues parsed from A04_STATUS_v258.md, A04_SOURCE_v259.md, A04_STATE_v260.md and compared in code; changing inputs changes states/results. priority454 fixed-value record is distinguished. A04 individual not completed; A06 limited pass; A13 unresolved; formal adoption pending.\n\n'+'\n'.join('- '+', '.join(x) for x in rows)+'\n')
print('A04 real compare v262',rows)
