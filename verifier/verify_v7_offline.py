#!/usr/bin/env python3
"""Standalone Offline Verifier for CAIN-42 Superorganism V7 (stdlib only, zero engine imports).

Checks:
  1. Complete SHA-256 MANIFEST.sha256 integrity (no missing, unlisted, or modified files).
  2. Pre-launch frozen preregistration SHA-256 lock matches V7_PREREGISTRATION_FROZEN.json.
  3. Exact row count (504 rows = 3 domains x 12 seeds x 14 arms = 18,144 held-out evals).
  4. Exact statistical recomputation from raw experiments/v7_multidomain_raw.jsonl matches
     experiments/V7_STATISTICS.json on every arm solve rate & actual spent ops.
  5. Expanded 20-class adversarial suite records 20/20 PASS.
  6. Standing scientific status & 0 Class-E replications are strictly preserved (no inflation).
  7. Gate A-H ledger confirms overall_qualification == NOT_ACHIEVED and Gate G == NOT_STARTED.
"""
from __future__ import annotations

import collections
import hashlib
import json
import pathlib
import sys


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def verify(root: pathlib.Path) -> tuple[bool, list[str]]:
    fails: list[str] = []
    notes: list[str] = []

    def check(ok: bool, msg: str) -> None:
        (notes if ok else fails).append(("PASS " if ok else "FAIL ") + msg)

    # 1. Manifest
    man_path = root / "MANIFEST.sha256"
    check(man_path.is_file(), "MANIFEST.sha256 exists")
    if man_path.is_file():
        man = {}
        for ln in man_path.read_text().splitlines():
            if ln.strip():
                h, rel = ln.split("  ", 1)
                man[rel] = h
        present = {
            p.relative_to(root).as_posix()
            for p in root.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(root).parts and "__pycache__" not in p.relative_to(root).parts
        }
        present.discard("MANIFEST.sha256")
        missing = sorted(set(man) - present)
        extra = sorted(present - set(man))
        bad = sorted(p for p in set(man) & present if sha256_file(root / p) != man[p])
        check(not missing and not extra and not bad,
              f"manifest: {len(man)} files, missing={len(missing)}, extra={len(extra)}, bad={len(bad)} {bad[:3]}")

    # 2. Preregistration lock
    pf = root / "experiments/V7_PREREGISTRATION_FROZEN.json"
    ps = root / "experiments/V7_PREREGISTRATION_FROZEN.sha256"
    want_p = ps.read_text().strip().split()[0]
    got_p = sha256_file(pf)
    check(got_p == want_p, f"preregistration SHA-256 lock match ({got_p[:16]})")

    # 3. Raw rows & exact recomputation
    raw_rows = [json.loads(l) for l in (root / "experiments/v7_multidomain_raw.jsonl").read_text().splitlines() if l.strip()]
    stats = json.loads((root / "experiments/V7_STATISTICS.json").read_text())
    check(len(raw_rows) == 504 and stats["total_rows"] == 504, f"raw row count exact ({len(raw_rows)} == 504)")

    mismatches = []
    by_da = collections.defaultdict(list)
    for r in raw_rows:
        by_da[(r["domain"], r["arm"])].append(r)
    for dom, drep in stats["domains"].items():
        for arm, arep in drep["arms"].items():
            rs = by_da[(dom, arm)]
            sr = round(sum(x["solve_rate"] for x in rs) / len(rs), 6)
            ao = round(sum(x["actual_spent_ops_per_task"] for x in rs) / len(rs), 2)
            if abs(sr - arep["mean_solve_rate"]) > 1e-6 or abs(ao - arep["mean_actual_spent_ops_per_task"]) > 0.02:
                mismatches.append(f"{dom}/{arm}")
    check(not mismatches, f"exact statistical recomputation from raw JSONL (mismatches={mismatches})")

    # 4. Adversarial suite 20/20 PASS
    adv = json.loads((root / "adversarial/V7_ADVERSARIAL_TEST_RESULTS.json").read_text())
    check(adv["passed"] == 20 and adv["total"] == 20 and adv["overall"] == "PASS",
          f"adversarial suite {adv['passed']}/{adv['total']} {adv['overall']}")

    # 5. Standing scientific status & Gate A-H honesty
    gates = json.loads((root / "V7_GATE_A_H_LEDGER.json").read_text())
    nov = json.loads((root / "V7_FOUR_TIER_NOVELTY_REGISTRY.json").read_text())
    readme = (root / "README.md").read_text()
    check(
        "NOT ESTABLISHED" in readme and "EXPERIMENTAL" in readme and gates["overall_qualification"] == "NOT_ACHIEVED",
        "standing scientific status preserved (AGI NOT ESTABLISHED / RSI EXPERIMENTAL / QUALIFICATION NOT ACHIEVED)",
    )
    check(
        gates["gates"]["Gate_G_Independent_Reproduction"]["current_v7"] == "NOT_STARTED" and nov["tier_4_claims_count"] == 0,
        "Gate G NOT_STARTED (0 Class-E replications) and Tier-4 claims honestly 0",
    )

    return not fails, notes + fails


if __name__ == "__main__":
    r = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
    ok, lines = verify(r)
    for ln in lines:
        print(ln)
    print(f"\nSUMMARY: {'VERIFIED' if ok else 'FAILED'} ({sum(1 for l in lines if l.startswith('PASS'))}/{len(lines)} checks passed)")
    raise SystemExit(0 if ok else 1)
