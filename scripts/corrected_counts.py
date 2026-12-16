#!/usr/bin/env python3
"""Recount PRs with a behavioral difference, without the error_signature artifact. Read-only, no LLM calls.

Run from the repo root:  python3 scripts/corrected_counts.py

Before it was fixed, run.error_signature() took the first stderr line containing "error" in any case. For QuantLib that is often the include
path ".../<commit sha>/./ql/errors.hpp:29,", which differs between versions because of the sha, so a program that fails
the same way on both versions was stored as compile_diff [both] instead of invalid. Here only lines with "error:" count.
"""
import json
import re
from pathlib import Path


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def signature(stderr):
    for line in stderr.splitlines():
        if "error:" in line:
            msg = re.sub(r"‘[^’]*’|'[^']*'|\"[^\"]*\"", "''", line.split("error:", 1)[1])
            return re.sub(r"\d+", "N", msg).strip()
    return ""


def is_artifact(r):
    return (r["status"] == "compile_diff" and r["compile_failed_on"] == "both"
            and signature(r["old"]["compile_stderr"]) == signature(r["new"]["compile_stderr"]))


def scan(target, folder, report):
    """-> {pr: set of rounds whose programs (or their repairs) show a real difference}, artifact count"""
    prs, artifacts = {}, 0
    for p in load(report)["prs"]:
        d = Path("data") / target / folder / str(p["pr"])
        entries, res = load(d / "generated.json")["tests"], load(d / "results.json")["tests"]
        by, rounds = {e["file"]: e for e in entries}, set()
        for e in entries:
            r = res.get(e["file"])
            if e.get("superseded_by") or not r or r["status"] not in ("output_diff", "compile_diff"):
                continue
            if is_artifact(r):
                artifacts += 1
                continue
            while e.get("fixes"):
                e = by[e["fixes"]]
            rounds.add(e.get("round", 0))
        prs[int(p["pr"])] = rounds
    return prs, artifacts


for t in ("nlohmann-json", "quantlib", "duckdb"):
    full, a = scan(t, "tests", f"results/{t}/report.json")
    base, b = scan(t, "baseline", f"results/{t}/baseline/report.json")
    both = sorted(set(full) & set(base))
    n = sum(map(bool, full.values()))
    print(f"{t}: full pipeline {n} of {len(full)} PRs ({100 * n / len(full):.0f}%); artifacts removed: full {a}, basic {b}")
    print(f"  on the {len(both)} PRs run by both: basic {sum(bool(base[p]) for p in both)}, "
          f"full without refine programs {sum(0 in full[p] for p in both)}, full {sum(bool(full[p]) for p in both)}; "
          f"only full {sum(bool(full[p]) and not base[p] for p in both)}, only basic {sum(bool(base[p]) and not full[p] for p in both)}")
