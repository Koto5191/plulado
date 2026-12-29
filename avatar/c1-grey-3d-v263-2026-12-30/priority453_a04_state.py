import csv
from pathlib import Path
root=Path(__file__).resolve().parent
spec=(root/'CLASSIFICATION_SPEC.md').read_text()
src=(root/'priority432_cross_consistency.py').read_text()
assert 'assert term in spec' in src
for t in ['segment_interior','segment_endpoint','point_itself','lexicographic']:
    assert t in spec and t in src
assert "['no_unverified_claimed_verified','pass']" in src
old=(root/'A04_STATUS_v258.md').read_text()
new=(root/'A04_SOURCE_v259.md').read_text()
rows=[
 ['spec_terms_present','source_confirmed','assert term in spec and four terms in spec'],
 ['no_unverified_claimed_verified','source_unconfirmed','pass written without assert/input check'],
 ['a04_automatic','pass_v253','automatic cross-table'],
 ['a04_individual','not_completed','not claimed pass'],
 ['a06_individual','pass_limited','seven-pair record correspondence only'],
 ['a13_labels','unresolved','seven mismatches remain'],
 ['v258_status_record','historical','two source items unconfirmed at v258 time; not overwritten'],
 ['v259_source_record','current','one confirmed, one unconfirmed'],
 ['formal_adoption','pending','not decided'],
]
with open(root/'priority453-a04-state.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['item','state','basis']);w.writerows(rows)
(root/'A04_STATE_v260.md').write_text('# A04 state v260\n\n- spec_terms_present: source_confirmed (assert term in spec; four terms present)\n- no_unverified_claimed_verified: source_unconfirmed\n- A04 automatic: pass (v253)\n- A04 individual: not completed\n- A06 individual: pass limited to seven-pair record correspondence\n- A13: unresolved\n- v258 record is historical (two unconfirmed then), not overwritten; v259/v260 record is current\n- formal adoption: pending\n')
print('A04 state v260 recorded')
