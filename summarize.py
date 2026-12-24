#!/usr/bin/env python3
"""Median-of-rounds comparison of criterion baselines old1..oldN / new1..newN."""
import json, pathlib, statistics as st, sys
root = pathlib.Path(sys.argv[1]); rows = {}
for p in root.rglob("estimates.json"):
    base = p.parent.name
    if base[:3] in ("old", "new") and base[3:].isdigit():
        case = str(p.parent.parent.relative_to(root))
        rows.setdefault(case, {}).setdefault(base[:3], []).append(
            json.loads(p.read_text())["median"]["point_estimate"])
if not rows: sys.exit("no old*/new* baselines found")
print("| case | rounds | level 2 (ns) | default (ns) | change | spread within arm |\n|---|---|---|---|---|---|")
for case, r in sorted(rows.items()):
    if len(r) != 2: sys.exit(f"{case}: only one arm ran")
    o, n = st.median(r["old"]), st.median(r["new"])
    spread = max((max(v) - min(v)) / min(v) for v in r.values()) * 100
    print(f"| {case} | {len(r['old'])}/{len(r['new'])} | {o:.1f} | {n:.1f} | {(n/o-1)*100:+.1f}% | {spread:.1f}% |")
