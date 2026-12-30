import csv,tempfile
from pathlib import Path
r=Path(__file__).resolve().parent
# reuse exact extractor by importing functions via exec of definitions only
src=(r/'priority456_a04_mutation.py').read_text();ns={'__file__':str(r/'priority456_a04_mutation.py')};exec(src.split("expected=")[0],ns);state=ns['state'];texts=ns['texts']
rows=[]
cases={
'spec_terms_present':('source_confirmed',texts['v260'],'two source items unconfirmed','','spec_terms_present: maybe'),
'no_unverified_claimed_verified':('source_unconfirmed',texts['v260'],'no_unverified_claimed_verified: source confirmed','','no_unverified_claimed_verified: maybe'),
'a04_individual':('not_completed',texts['v260'],'individual confirmation completed','','a04 individual maybe'),
'separation':('separated',texts['v260'],'A04 automatic only','','automatic and individual maybe')}
with tempfile.TemporaryDirectory() as td:
 for item,(exp,normal,diff,missing,amb) in cases.items():
  for name,text in [('normal',normal),('different',diff),('missing',missing),('ambiguous',amb)]:
   p=Path(td)/f'{item}-{name}.md';p.write_text(text);val=state(p.read_text(),item)
   result='match' if val==exp else ('not_found' if val=='not_found' else 'mismatch')
   rows.append([item,name,exp,val,result,'copy_file_read'])
assert all(x[4]=='match' for x in rows[::4]) and all(x[4]!='match' for x in rows if x[1]!='normal')
with open(r/'priority457-a04-extract.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['item','case','expected','extracted','result','method']);w.writerows(rows)
(r/'A04_EXTRACT_v264.md').write_text('# A04 extract v264\n\nNormal match; different values are mismatch or not_found; missing/ambiguous not_found. Extracted value and result recorded separately. Copy files read from temporary directory; originals unchanged. A04 individual not completed; A13 unresolved; formal adoption pending.\n\n'+'\n'.join('- '+', '.join(x) for x in rows)+'\n')
print('extract cases confirmed')
