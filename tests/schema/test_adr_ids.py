#!/usr/bin/env python3
"""The decision log is the audit trail: an ADR id must identify exactly one decision.

Written after 2026-12-22, when docs/DECISIONS.md was found to carry TWO decisions numbered ADR-090 and TWO
numbered ADR-091 — the 2026-12-17 pair (agent-team roles; design engine and optimisation) and a 2026-12-21 pair
written in a parallel session that reused the numbers. Every citation of "ADR-090" in the repository then
resolved to two different decisions, which is a defect in the record itself even though no engineering number
moved. The 2026-12-21 pair is now ADR-098 / ADR-099.

Three things are checked:
  1. no id appears twice as a heading;
  2. no heading is malformed (ADR ids are zero-padded to three digits);
  3. every ADR cited anywhere in the repository exists as a heading, so a citation cannot dangle.
"""
import os
import re
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEC = os.path.join(R, "docs", "DECISIONS.md")

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


text = open(DEC, encoding="utf-8").read()
headings = re.findall(r"^## (ADR-\S+)", text, re.M)

t("the decision log has headings at all", len(headings) > 50, f"{len(headings)} found")

seen, dupes = set(), []
for h in headings:
    if h in seen:
        dupes.append(h)
    seen.add(h)
t("no ADR id is used twice", not dupes, ", ".join(sorted(set(dupes))) or "all unique")

bad = [h for h in headings if not re.fullmatch(r"ADR-\d{3}", h)]
t("every ADR heading is ADR-nnn", not bad, ", ".join(bad) or "all well formed")

# every citation resolves. Scan the repository's own text, not vendor or generated trees.
SKIP = {".git", "node_modules", "vendor", "dist", "baseline", "history", "__pycache__"}
cited = {}
for base, dirs, files in os.walk(R):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for f in files:
        if not f.endswith((".md", ".py", ".js", ".json")):
            continue
        p = os.path.join(base, f)
        try:
            s = open(p, encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        for m in re.findall(r"ADR-\d{3}", s):
            cited.setdefault(m, set()).add(os.path.relpath(p, R))

dangling = {a: sorted(v) for a, v in cited.items() if a not in seen}
t("every ADR cited in the repository exists in the decision log", not dangling,
  "; ".join(f"{a} cited in {', '.join(v[:3])}" for a, v in sorted(dangling.items())) or
  f"{len(cited)} distinct ids cited, all resolve")

# the specific regression: the two pairs must be four distinct decisions
for adr, must in (("ADR-090", "Design engine and optimisation"),
                  ("ADR-091", "Agent team"),
                  ("ADR-098", "Barrier load case selectable"),
                  ("ADR-099", "SB42 girder ULS compared on the engineer's load basis")):
    m = re.search(r"^## " + adr + r" (.*)$", text, re.M)
    t(f"{adr} is the one decision it should be", bool(m) and m.group(1).startswith(must),
      (m.group(1)[:60] if m else "heading absent"))

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
