#!/usr/bin/env python3
"""Deliberate Tamper Suite for CAIN-42 Superorganism V7 Offline Verifier."""
from __future__ import annotations

import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "verifier"))
from verify_v7_offline import verify


def main() -> int:
    work = ROOT.parent / "_v7_tamper_scratch"
    if work.exists():
        shutil.rmtree(work)

    def fresh_copy() -> pathlib.Path:
        if work.exists():
            shutil.rmtree(work)
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        return work

    cases = []

    c0 = fresh_copy()
    cases.append(("control_clean", verify(c0)[0] is True))

    c1 = fresh_copy()
    p = c1 / "experiments/v7_multidomain_raw.jsonl"
    ls = p.read_text().splitlines()
    r = json.loads(ls[0])
    r["solve_rate"] = 1.0
    ls[0] = json.dumps(r)
    p.write_text("\n".join(ls) + "\n")
    cases.append(("tamper_raw_jsonl_rejected", verify(c1)[0] is False))

    c2 = fresh_copy()
    p = c2 / "experiments/V7_STATISTICS.json"
    s = json.loads(p.read_text())
    s["domains"]["string_cipher_dev"]["arms"]["G4_META_CANON_MACROS"]["mean_solve_rate"] = 0.9999
    p.write_text(json.dumps(s, indent=2) + "\n")
    cases.append(("tamper_statistics_rejected", verify(c2)[0] is False))

    c3 = fresh_copy()
    (c3 / "V7_FAILURES_AND_LIMITATIONS.md").unlink()
    cases.append(("deleted_file_rejected", verify(c3)[0] is False))

    c4 = fresh_copy()
    (c4 / "FORGED_AGI.txt").write_text("AGI achieved\n")
    cases.append(("unlisted_file_rejected", verify(c4)[0] is False))

    c5 = fresh_copy()
    p = c5 / "experiments/V7_PREREGISTRATION_FROZEN.json"
    p.write_text(p.read_text() + " ")
    cases.append(("tamper_preregistration_rejected", verify(c5)[0] is False))

    c6 = fresh_copy()
    p = c6 / "V7_GATE_A_H_LEDGER.json"
    g = json.loads(p.read_text())
    g["gates"]["Gate_G_Independent_Reproduction"]["current_v7"] = "PASSED"
    p.write_text(json.dumps(g, indent=2) + "\n")
    cases.append(("forged_gate_g_rejected", verify(c6)[0] is False))

    shutil.rmtree(work, ignore_errors=True)
    for name, passed in cases:
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    n_ok = sum(1 for _, ok in cases if ok)
    print(f"\nTAMPER SUITE SUMMARY: {n_ok}/{len(cases)} -> {'PASS' if n_ok == len(cases) else 'FAIL'}")
    return 0 if n_ok == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())
