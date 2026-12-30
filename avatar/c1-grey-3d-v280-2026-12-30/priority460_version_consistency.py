#!/usr/bin/env python3
"""v267: version/reference consistency audit across v258-v266 records.
Reads sibling submission folders (previous submissions) and this folder's
accumulated A04 records. Records facts only; no fix proposals, no changes
to existing files."""
import csv, re
from pathlib import Path
HERE=Path(__file__).resolve().parent
BASE=HERE.parent
FOLDERS={258:"c1-grey-3d-v258-2026-12-29",259:"c1-grey-3d-v259-2026-12-30",
260:"c1-grey-3d-v260-2026-12-30",261:"c1-grey-3d-v261-2026-12-30",
262:"c1-grey-3d-v262-2026-12-30",263:"c1-grey-3d-v263-2026-12-30",
264:"c1-grey-3d-v264-2026-12-30",265:"c1-grey-3d-v265-2026-12-30",
266:"c1-grey-3d-v266-2026-12-30"}
rows=[]
def add(v,file,loc,item,stated,actual,cls,note=""):
    rows.append([v,file,loc,item,stated,actual,cls,note])
for v,name in FOLDERS.items():
    f=BASE/name
    assert f.is_dir(), name
    readme=(f/"README.md").read_text()
    audit=(f/"AUDIT_SUMMARY.md").read_text()
    runlog=(f/"run.log").read_text()
    sha=(f/"SHA256SUMS.txt").read_text().strip().splitlines()
    nfiles=len([p for p in f.iterdir() if p.is_file()])
    m=re.match(r"# C1 grey 3D v(\d+)",readme)
    add(v,"README.md","line 1","readme_title_version",m.group(1) if m else "not_found",v,
        "current" if m and int(m.group(1))==v else "mismatch")
    steps=len(re.findall(r"^\d+\. `python3 ",readme,re.M))
    runsteps=len(re.findall(r"exit code: 0",runlog))
    add(v,"README.md","numbered list","formal_steps_stated",steps,runsteps,
        "current" if steps==runsteps else "mismatch","run.log exit-code-0 count")
    m=re.search(r"submitted folder contains (\d+) files",readme)
    add(v,"README.md","submission identity","submitted_files_stated",m.group(1) if m else "not_found",nfiles,
        "current" if m and int(m.group(1))==nfiles else "mismatch","actual files in folder")
    m=re.search(r"other (\d+) submitted files",readme)
    add(v,"README.md","submission identity","sha_targets_stated",m.group(1) if m else "not_found",len(sha),
        "current" if m and int(m.group(1))==len(sha) else "mismatch")
    m=re.match(r"# Audit summary v(\d+)",audit)
    hv=int(m.group(1)) if m else -1
    add(v,"AUDIT_SUMMARY.md","line 1","audit_heading_version",hv,v,
        "current" if hv==v else "stale_past_version",
        "" if hv==v else f"heading remains v{hv}")
    m=re.search(r"The folder contains (\d+) submitted files\. `SHA256SUMS\.txt` lists SHA-256 values for the other (\d+) files",audit)
    if m:
        add(v,"AUDIT_SUMMARY.md","submission identity","audit_counts_stated",
            f"{m.group(1)}/{m.group(2)}",f"{nfiles}/{len(sha)}",
            "current" if (int(m.group(1)),int(m.group(2)))==(nfiles,len(sha)) else "mismatch")
    else:
        add(v,"AUDIT_SUMMARY.md","submission identity","audit_counts_stated","not_found",f"{nfiles}/{len(sha)}","undetermined")
    # reproduction section step wording (digits form steps 1-N)
    m=re.search(r"steps 1-(\d+)",audit)
    if m:
        add(v,"AUDIT_SUMMARY.md","reproduction section","audit_steps_stated",m.group(1),steps,
            "current" if int(m.group(1))==steps else "stale_past_version")
    # run.log version reference in README
    m=re.search(r"`run\.log` records the actual v(\d+) execution",readme)
    add(v,"README.md","submission identity","runlog_version_reference",
        m.group(1) if m else "not_found",v,
        "current" if m and int(m.group(1))==v else "mismatch")
    m=re.search(r"`run\.log` is the actual v(\d+) execution record for the ([a-z-]+)-step procedure",audit)
    if m:
        add(v,"AUDIT_SUMMARY.md","submission identity line","audit_runlog_reference",
            f"v{m.group(1)} {m.group(2)}-step",f"v{v} {steps}-step",
            "current" if int(m.group(1))==v else "stale_past_version")
    # A04/A06/A13 state mentions in AUDIT (presence only)
    for item,pat in [("a04_individual_mention",r"A04 individual"),
                     ("a06_limited_mention",r"A06"),
                     ("a13_unresolved_mention",r"A13")]:
        add(v,"AUDIT_SUMMARY.md","whole file",item,
            "present" if re.search(pat,audit) else "absent","-","recorded")
# AUDIT_SUMMARY in v266: classify heading vs later v266 addition
audit266=(BASE/FOLDERS[266]/"AUDIT_SUMMARY.md").read_text()
add(266,"AUDIT_SUMMARY.md","line 1 vs later sections","heading_vs_body",
    "heading v259; body contains v266 counts 523/522/186","-","mixed_current_and_stale",
    "no evidence in file whether stale heading is intentional history or update omission")
add(266,"AUDIT_SUMMARY.md","whole file","stale_reason_evidence",
    "no statement found explaining heading version","-","undetermined",
    "intentional-history vs update-omission cannot be decided from file alone")
# A04 records accumulated in this folder: state per record generation
for fn in ["A04_STATUS_v258.md","A04_SOURCE_v259.md","A04_STATE_v260.md",
           "A04_COMPARE_v261.md","A04_REALCOMPARE_v262.md","A04_MUTATION_v263.md",
           "A04_EXTRACT_v264.md","A04_FALSEPOSITIVE_v265.md","A04_UNCERTAINTY_v266.md"]:
    t=(HERE/fn).read_text()
    add(fn[-6:-3],fn,"whole file","a04_individual_not_completed",
        "present" if "not completed" in t or "not_completed" in t else "absent","-","recorded")
    add(fn[-6:-3],fn,"whole file","a13_unresolved",
        "present" if ("A13" in t and ("unresolved" in t or "未解消" in t)) else "absent","-","recorded")
with open(HERE/"priority460-version-consistency.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["version","file","location","item","stated","actual","classification","note"]); w.writerows(rows)
stale=[r for r in rows if r[6] in ("stale_past_version","mismatch","mixed_current_and_stale")]
md=["# Version/reference consistency v267","",
"Scope: v258-v266 README, AUDIT_SUMMARY, A04 records and run.log.",
"Facts only; no fix proposals. Existing files unchanged.",
"Source folders v258-v266 are the previous submissions read as-is; this folder alone does not contain their README/AUDIT_SUMMARY/run.log.","",
f"Rows recorded: {len(rows)}. Stale/mismatch/mixed rows: {len(stale)}.",""]
for r in stale:
    md.append(f"- v{r[0]} {r[1]} ({r[2]}) {r[3]}: stated {r[4]}, actual {r[5]}, {r[6]}. {r[7]}")
md+=["","A04 individual confirmation remains not completed; A06 limited pass",
"(seven-pair record correspondence) is maintained; A13 seven label",
"mismatches remain unresolved; formal adoption remains pending.",
"Whether stale descriptions are intentional history or update omissions",
"cannot be decided from the files alone where no explanatory statement exists."]
(HERE/"VERSION_CONSISTENCY_v267.md").write_text("\n".join(md)+"\n")
print(f"rows={len(rows)} stale_or_mismatch={len(stale)}")
