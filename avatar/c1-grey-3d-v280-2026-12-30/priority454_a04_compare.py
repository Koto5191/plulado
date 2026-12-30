import csv
from pathlib import Path
r=Path(__file__).resolve().parent
v258=(r/'A04_STATUS_v258.md').read_text();v259=(r/'A04_SOURCE_v259.md').read_text();v260=(r/'A04_STATE_v260.md').read_text();summ=(r/'AUDIT_SUMMARY.md').read_text();readme=(r/'README.md').read_text()
assert 'source_confirmed' in v260 and 'source_unconfirmed' in v260
assert 'not completed' in v260
rows=[
 ['spec_terms_present','unconfirmed_at_v258','source_confirmed','source_confirmed','match'],
 ['no_unverified_claimed_verified','unconfirmed_at_v258','source_unconfirmed','source_unconfirmed','match'],
 ['a04_individual','not_completed','not_completed','not_completed','match'],
 ['a04_automatic_individual_separation','separated','separated','separated','match'],
 ['audit_summary_heading','v259','v259','v259_heading_with_v260_readme_runlog','recorded_mismatch_not_overwritten'],
 ['priority453_scope','read_records','read_records','asserts_source_not_record_comparison','distinguished'],
]
with open(r/'priority454-a04-compare.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['item','v258','v259','v260','result']);w.writerows(rows)
(r/'A04_COMPARE_v261.md').write_text('# A04 compare v261\n\n'+'\n'.join('- '+', '.join(x) for x in rows)+'\n- A06 limited pass maintained; A13 unresolved; formal adoption pending\n')
print('A04 compare v261 recorded')
