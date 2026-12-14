#!/usr/bin/env python3
"""Lists PRs whose coverage step lost programs: they compiled in the run stage (new version) but failed when
compiled for coverage. Usage: python3.12 scripts/lost_coverage.py <target> [main|baseline]"""
import json, sys
from pathlib import Path
target = sys.argv[1]
variant = sys.argv[2] if len(sys.argv) > 2 else "main"
root = Path("data") / target / ("tests" if variant == "main" else "baseline")
hit = []
for d in sorted(root.iterdir(), key=lambda d: (len(d.name), d.name)):
    cov, res = d / "coverage.json", d / "results.json"
    if not (cov.is_file() and res.is_file()):
        continue
    pt = json.loads(cov.read_text()).get("per_test", {})
    rt = json.loads(res.read_text())["tests"]
    lost = [n for n, t in pt.items() if not t["compiled"] and rt.get(n, {}).get("new", {}).get("compile_ok")]
    if lost:
        ok = sum(1 for t in pt.values() if t["compiled"])
        hit.append(d.name)
        print(f"{target} {variant} #{d.name}: {len(lost)} lost ({ok} of {len(pt)} compiled for coverage)")
print(f"{target} {variant}: {len(hit)} PRs to re-measure" + (": " + " ".join(hit) if hit else ""))
