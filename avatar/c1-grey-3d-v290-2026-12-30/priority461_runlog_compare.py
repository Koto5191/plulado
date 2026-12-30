#!/usr/bin/env python3
"""v268: README command sequence vs run.log command sequence, v258-v266."""
import csv,re
from pathlib import Path
HERE=Path(__file__).resolve().parent; BASE=HERE.parent
F={258:"c1-grey-3d-v258-2026-12-29",259:"c1-grey-3d-v259-2026-12-30",260:"c1-grey-3d-v260-2026-12-30",261:"c1-grey-3d-v261-2026-12-30",262:"c1-grey-3d-v262-2026-12-30",263:"c1-grey-3d-v263-2026-12-30",264:"c1-grey-3d-v264-2026-12-30",265:"c1-grey-3d-v265-2026-12-30",266:"c1-grey-3d-v266-2026-12-30"}
rows=[]
for v,name in F.items():
    f=BASE/name; assert f.is_dir(),name
    readme=(f/"README.md").read_text(); runlog=(f/"run.log").read_text()
    rc=re.findall(r"^\d+\. `(python3 [^`]+)`",readme,re.M)
    headers=[(int(a),int(b)) for a,b in re.findall(r"^# (\d+) / (\d+)$",runlog,re.M)]
    lc=re.findall(r"^\$ (python3 .+)$",runlog,re.M)
    exits=[int(x) for x in re.findall(r"^exit code: (\d+)$",runlog,re.M)]
    seq_match = rc==lc
    first_diff=""
    if not seq_match:
        for i,(a,b) in enumerate(zip(rc,lc),1):
            if a!=b: first_diff=f"step {i}: README {a} vs run.log {b}"; break
        else: first_diff=f"length differs README {len(rc)} run.log {len(lc)}"
    headers_ok = headers==[(i,len(rc)) for i in range(1,len(rc)+1)]
    nonzero=[i+1 for i,e in enumerate(exits) if e!=0]
    rows.append([v,len(rc),len(lc),len(headers),len(exits),
                 "match" if seq_match else "mismatch",
                 "continuous" if headers_ok else "not_continuous",
                 ",".join(map(str,nonzero)) if nonzero else "none",
                 first_diff])
with open(HERE/"priority461-runlog-compare.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["version","readme_commands","runlog_commands","headers","exit_codes","sequence","headers_continuous","nonzero_exit_steps","first_difference"]); w.writerows(rows)
md=["# README/run.log command comparison v268","",
"Scope: v258-v266 README formal command sequence vs run.log executed command sequence.",
"Past folders read as-is; no file changed. This folder alone does not contain their README/run.log.",""]
for r in rows:
    md.append(f"- v{r[0]}: README {r[1]} commands, run.log {r[2]} commands, headers {r[3]}, exit codes {r[4]}, sequence {r[5]}, headers {r[6]}, nonzero exits {r[7]}."+(f" First difference: {r[8]}" if r[8] else ""))
md+=["","A04 individual confirmation remains not completed; A06 limited pass is maintained;",
"A13 seven label mismatches remain unresolved; formal adoption remains pending."]
(HERE/"RUNLOG_COMPARE_v268.md").write_text("\n".join(md)+"\n")
print(rows)
