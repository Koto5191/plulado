#!/usr/bin/env python3
"""Record raw before/after evidence that importing CASES and running the
priority415 invariance tests alone do not change the priority414 CSV.

Writes priority416-import-evidence.txt with UTC timestamps (microsecond
precision), SHA256, and modification time (ns since epoch and ISO UTC)
of priority414-classifier-tests.csv before/after each action, plus the
exact commands and exit code. Exits nonzero if hash or mtime changes.
"""
import hashlib
import os
import subprocess
import sys
from datetime import datetime, timezone

CSV = "priority414-classifier-tests.csv"
OUT = "priority416-import-evidence.txt"
lines = []


def now_utc():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def snapshot(label):
    st = os.stat(CSV)
    h = hashlib.sha256(open(CSV, "rb").read()).hexdigest()
    mtime_iso = datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(timespec="microseconds")
    lines.append(f"{label}_recorded_at_utc: {now_utc()}")
    lines.append(f"{label}_file: {CSV}")
    lines.append(f"{label}_sha256: {h}")
    lines.append(f"{label}_mtime_ns: {st.st_mtime_ns}")
    lines.append(f"{label}_mtime_utc: {mtime_iso}")
    lines.append(f"{label}_size_bytes: {st.st_size}")
    return h, st.st_mtime_ns


lines.append("priority416 import side-effect raw evidence")
lines.append(f"started_at_utc: {now_utc()}")
lines.append("time_method: datetime.now(timezone.utc) microsecond precision; mtime from os.stat st_mtime_ns")
lines.append("")

lines.append("action_1: import CASES from priority414_classifier_tests")
lines.append("action_1_command: python3 -c \"from priority414_classifier_tests import CASES\" (executed in-process below)")
h1, m1 = snapshot("action_1_before")
from priority414_classifier_tests import CASES  # noqa: E402
lines.append(f"action_1_imported_cases: {len(CASES)}")
h2, m2 = snapshot("action_1_after")
lines.append(f"action_1_sha256_unchanged: {str(h1 == h2).lower()}")
lines.append(f"action_1_mtime_unchanged: {str(m1 == m2).lower()}")
lines.append("")

lines.append("action_2: run priority415 invariance tests alone (formal step 141 command)")
lines.append("action_2_command: python3 priority415_invariance_tests.py")
h3, m3 = snapshot("action_2_before")
proc = subprocess.run([sys.executable, "priority415_invariance_tests.py"],
                      capture_output=True, text=True)
lines.append(f"action_2_exit_code: {proc.returncode}")
for ln in proc.stdout.strip().splitlines():
    lines.append(f"action_2_stdout: {ln}")
h4, m4 = snapshot("action_2_after")
lines.append(f"action_2_sha256_unchanged: {str(h3 == h4).lower()}")
lines.append(f"action_2_mtime_unchanged: {str(m3 == m4).lower()}")
lines.append("")
lines.append(f"finished_at_utc: {now_utc()}")
ok = (h1 == h2 == h3 == h4) and (m1 == m2 == m3 == m4) and proc.returncode == 0
lines.append(f"all_unchanged: {str(ok).lower()}")
lines.append("note: unchanged mtime alone does not prove no write occurred; "
             "this evidence is to be judged together with the code structure "
             "(test execution and CSV writing only under __main__).")
lines.append("note: the SHA256 of this evidence file itself is recorded in SHA256SUMS.txt.")

with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
sys.exit(0 if ok else 1)
