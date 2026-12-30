import csv,tempfile
from pathlib import Path
r=Path(__file__).resolve().parent
src=(r/'priority456_a04_mutation.py').read_text();ns={'__file__':str(r/'priority456_a04_mutation.py')};exec(src.split("expected=")[0],ns);state=ns['state']
# extractor unchanged (priority456/priority457 not modified). Test false detection:
# recognizable different value, normal+different coexisting (both orders),
# contradictory statements, unrelated context containing trigger words.
cases={
'spec_terms_present':('source_confirmed',[
 ('recognizable_different','two source items unconfirmed','yes'),
 ('coexist_normal_first','spec_terms_present: source_confirmed\ntwo source items unconfirmed','yes'),
 ('coexist_different_first','two source items unconfirmed\nspec_terms_present: source_confirmed','yes'),
 ('contradictory','spec_terms_present: source_confirmed. However, two source items unconfirmed.','yes'),
 ('unrelated_context','In an unrelated report, two source items unconfirmed were mentioned.','yes')]),
'no_unverified_claimed_verified':('source_unconfirmed',[
 ('recognizable_different','two source items unconfirmed','yes'),
 ('coexist_normal_first','no_unverified_claimed_verified: source_unconfirmed\ntwo source items unconfirmed','yes'),
 ('coexist_different_first','two source items unconfirmed\nno_unverified_claimed_verified: source_unconfirmed','yes'),
 ('contradictory','no_unverified_claimed_verified: source_unconfirmed. However, two source items unconfirmed.','yes'),
 ('unrelated_context','In an unrelated report, two source items unconfirmed were mentioned.','yes')]),
'a04_individual':('not_completed',[
 ('recognizable_different','individual confirmation completed','no'),
 ('coexist_normal_first','individual: not completed\nindividual confirmation completed','no'),
 ('coexist_different_first','individual confirmation completed\nindividual: not completed','no'),
 ('contradictory','individual: not completed. However, individual confirmation completed.','no'),
 ('unrelated_context','In an unrelated report, individual confirmation not completed was mentioned.','yes')]),
'separation':('separated',[
 ('recognizable_different','automatic and individual are merged','no'),
 ('coexist_normal_first','separated\nnot separated','no'),
 ('coexist_different_first','not separated\nseparated','no'),
 ('contradictory','The records are separated. However, they are not separated.','no'),
 ('unrelated_context','The two rooms are separated by a wall.','yes')])}
rows=[]
with tempfile.TemporaryDirectory() as td:
 for item,(exp,tests) in cases.items():
  for name,text,recognizable in tests:
   p=Path(td)/f'{item}-{name}.md';p.write_text(text);val=state(p.read_text(),item)
   result='match' if val==exp else ('not_found' if val=='not_found' else 'mismatch')
   rows.append([item,name,exp,recognizable,val,result,text.replace(chr(10),' / ')])
# honest expectations: recognizable different values give mismatch only where extractor knows them;
# coexisting/contradictory normal phrase masks the different statement (match);
# unrelated trigger words are falsely extracted.
by={(x[0],x[1]):x[5] for x in rows}
assert by[('spec_terms_present','recognizable_different')]=='mismatch'
assert by[('no_unverified_claimed_verified','recognizable_different')]=='mismatch'
assert by[('a04_individual','recognizable_different')]=='not_found'
assert by[('separation','recognizable_different')]=='not_found'
assert all(by[(i,c)]=='match' for i in cases for c in ['coexist_normal_first','coexist_different_first','contradictory'])
assert by[('separation','unrelated_context')]=='match'
with open(r/'priority458-a04-falsepositive.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['item','case','expected','recognizable_different_available','extracted','result','input_text']);w.writerows(rows)
(r/'A04_FALSEPOSITIVE_v265.md').write_text('# A04 false-positive v265\n\nExtractor unchanged. Recognizable different values: mismatch for spec_terms_present and no_unverified_claimed_verified; a04_individual and separation have no recognizable different value (not_found, not mismatch). Normal and different statements coexisting, in either order, and contradictory statements all extract the normal value (match), so the different statement is masked. Unrelated context containing trigger words is extracted as if it were the record state (separation: rooms separated by a wall gives separated). Input text and extracted value recorded per case. Originals unchanged. A04 individual not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.\n\n'+'\n'.join('- '+', '.join(x) for x in rows)+'\n')
print('false-positive cases recorded')
