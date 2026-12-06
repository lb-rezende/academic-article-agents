"""Build two blind packets for the cold-reader calibration.

Packet A: befores of even-indexed cases + afters of odd-indexed; packet B: the complement.
No agent sees both versions of a case or knows which version it reads. Mapping kept in key.json.
"""
import json
import random
import re
import sys
from pathlib import Path

fixture, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
text = fixture.read_text(encoding="utf-8")
cases = []
for m in re.finditer(r"^## (C\d\d)\n(.*?)^### before\n(.*?)^### after\n(.*?)(?=^## C\d\d|\Z)", text, re.S | re.M):
    cid, meta, before, after = m.groups()
    get = lambda k: (re.search(rf"^- {k}: (.+)$", meta, re.M) or [None, ""])[1].strip()
    cases.append(dict(id=cid, rule=get("rule"), section=get("section"), status=get("after_status"),
                      before=before.strip(), after=after.strip()))

CODE = {"1": ["Q-CHAIN"], "2": ["Q-CHAIN"], "3": ["Q-LOOSE"], "4": ["Q-ORDER"], "5": ["Q-HOW", "Q-SOWHAT"],
        "6": ["Q-EXAMPLE"], "7": ["Q-NAME"], "8": ["Q-POINTER", "Q-NOTYET", "Q-TEASER"], "9": ["Q-PROC"],
        "10": ["Q-ATTR"], "11": ["Q-COUNT"], "12": ["Q-VOICE"]}
rng = random.Random(20261202)
key = {}
packets = {"A": [], "B": []}
for i, c in enumerate(sorted(cases, key=lambda c: c["id"])):
    codes = sorted({x for r in re.findall(r"\d+", c["rule"]) for x in CODE.get(r, [])})
    first, second = ("A", "B") if i % 2 == 0 else ("B", "A")
    packets[first].append((c, "before", codes))
    packets[second].append((c, "after", codes))
for name, items in packets.items():
    rng.shuffle(items)
    lines = [f"# Passages for a cold read (packet {name})", "",
             "Each passage is an excerpt from a project management research manuscript (en-GB).",
             "Treat each passage as a separate text. Do not carry anything from one passage to the next.", ""]
    for k, (c, version, codes) in enumerate(items, 1):
        pid = f"{name}{k:02d}"
        txt = c[version]
        if txt.startswith("[removed"):
            txt = "(passage removed from the text)"
        key[pid] = dict(case=c["id"], version=version, codes=codes, status=c["status"], section=c["section"])
        lines += [f"## Passage {pid} — {c['section']}", "", txt, ""]
    (out / f"packet_{name}.md").write_text("\n".join(lines), encoding="utf-8")
(out / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False), encoding="utf-8")
print({k: len(v) for k, v in packets.items()}, "passages ->", out)
