"""Score the cold-reader calibration: hits on befores, false alarms on ok afters."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

d = Path(sys.argv[1])
key = json.loads((d / "key.json").read_text(encoding="utf-8"))
raised = defaultdict(set)
nq = defaultdict(int)
for f in ("result_A.txt", "result_B.txt"):
    for line in (d / f).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*([AB]\d\d)\s*\|\s*(Q-[A-Z]+|NONE)", line)
        if m:
            raised[m.group(1)]
            if m.group(2) != "NONE":
                raised[m.group(1)].add(m.group(2)); nq[m.group(1)] += 1
missing = sorted(set(key) - set(raised))
rows, hits, nb, fa, na = [], 0, 0, 0, 0
for pid, k in sorted(key.items(), key=lambda kv: (kv[1]["case"], kv[1]["version"] != "before")):
    exp = set(k["codes"]); got = raised.get(pid, set())
    match = bool(exp & got)
    if k["version"] == "before":
        nb += 1; hits += match; mark = "hit" if match else "MISS"
    elif k["case"] == "C24":  # after = passage removed from the text; nothing to read
        mark = "(removed passage, not scored)"
    elif k["status"] == "ok":
        na += 1; fa += match; mark = "FALSE ALARM" if match else "quiet"
    else:
        mark = f"({k['status']}: {'flagged' if match else 'quiet'})"
    rows.append(f"| {k['case']} | {k['version']} | {pid} | {', '.join(sorted(exp))} | {', '.join(sorted(got)) or '—'} | {mark} |")
print("missing passages:", missing)
print("| Case | Version | Passage | Expected | Raised | Score |\n|---|---|---|---|---|---|")
print("\n".join(rows))
print(f"\nHITS on befores: {hits}/{nb} = {hits/nb:.0%} (target >= 60%)")
print(f"FALSE ALARMS on ok afters: {fa}/{na} = {fa/na:.0%} (target <= 15%)")
qb = sum(nq[p] for p, k in key.items() if k["version"] == "before")
qa = sum(nq[p] for p, k in key.items() if k["version"] == "after")
print(f"questions: befores {qb} ({qb/nb:.1f} each), afters {qa} ({qa/len([1 for k in key.values() if k['version']=='after']):.1f} each)")
