import csv
rows=[
["A06","individual_confirmation","pass_v257","seven pairs record correspondence only"],
["A13","label_mismatch","unresolved","touching_only vs proper_crossing not decided"],
["A04","dimension1_25_row_correspondence","automatic_pass_v253","25=21+4 key uniqueness and evidence string"],
["A04","cross_consistency_7","record_pass_source_partly_unconfirmed","spec_terms_present and no_unverified_claimed_verified source unconfirmed"],
["A04","individual_confirmation","not_completed","automatic and individual separated"],
["README177","input_output_description","corrected_v258","inputs five seven-pair CSVs; outputs priority450-a06-evidence.csv and A06_EVIDENCE_v257.md"],
]
with open("priority451-a04-status.csv","w",newline="") as f:
 w=csv.writer(f); w.writerow(["item","scope","status","note"]); w.writerows(rows)
open("A04_STATUS_v258.md","w").write("# A04 status v258\n\nA06 individual confirmation passed in v257 within seven-pair record correspondence only. A13 label mismatch unresolved. A04 dimension-1 25 row correspondence automatic pass in v253; cross-consistency seven record pass with two source items unconfirmed; A04 individual confirmation not completed. Automatic and individual are separated. Label correctness unresolved; formal adoption pending.\n")
print("a04 status")
