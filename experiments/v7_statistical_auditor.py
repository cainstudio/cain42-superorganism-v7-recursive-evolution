#!/usr/bin/env python3
"""CAIN-42 Superorganism V7 — Standalone Independent Statistical Auditor (zero engine imports).

Recomputes all per-arm metrics, paired differences, 95% paired bootstrap CIs (2,000 resamples),
exact paired sign-flip permutation p-values (all 2^12 = 4,096 flips), Holm-Bonferroni corrections,
and actual full-ledger spent-ops ratios directly from raw JSONL rows.
"""
from __future__ import annotations

import collections
import itertools
import json
import pathlib
import random
from typing import Any


def paired_bootstrap_ci(diffs: list[float], n_boot: int = 2000, seed: int = 20261215) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(diffs)
    means = [sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot)]
    means.sort()
    return round(means[int(0.025 * n_boot)], 6), round(means[int(0.975 * n_boot)], 6)


def exact_perm_p_one_sided(diffs: list[float]) -> float:
    n = len(diffs)
    obs = sum(diffs) / n
    ge = 0
    total = 1 << n
    for signs in itertools.product((-1.0, 1.0), repeat=n):
        if sum(s * d for s, d in zip(signs, diffs)) / n >= obs - 1e-12:
            ge += 1
    return round(ge / total, 6)


def holm_bonferroni(pvals: list[float]) -> list[float]:
    m = len(pvals)
    indexed = sorted(enumerate(pvals), key=lambda x: x[1])
    adj = [0.0] * m
    run_max = 0.0
    for rank, (idx, p) in enumerate(indexed):
        run_max = max(run_max, min(1.0, (m - rank) * p))
        adj[idx] = round(run_max, 6)
    return adj


def analyze(raw_jsonl: pathlib.Path, prereg_json: pathlib.Path, out_json: pathlib.Path) -> dict[str, Any]:
    prereg = json.loads(prereg_json.read_text())
    rows = [json.loads(l) for l in raw_jsonl.read_text().splitlines() if l.strip()]
    by_dom: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for r in rows:
        by_dom[r["domain"]].append(r)

    contrasts_spec = [
        ("H1_G4_vs_G0", "G4_META_CANON_MACROS", "G0_FROZEN_PLAIN", True, 0.10, 1.00),
        ("H2_V7G3_vs_V6G3", "G3_SOFT_EB_YIELD", "V6_FROZEN_G3_HARDPRUNE", True, 0.00, 1.00),
        ("H3_G4_vs_G1", "G4_META_CANON_MACROS", "G1_DISCOVER_R1", True, 0.02, 1.05),
        ("H4_G4_vs_HAND", "G4_META_CANON_MACROS", "C_HANDWRITTEN", True, 0.02, 1.15),
        ("H5_G4_vs_NONREC", "G4_META_CANON_MACROS", "C_COMPUTE_MATCHED_NONREC", True, 0.02, 1.05),
        ("H6_G2_vs_NO_INHERIT", "G2_LAW_COMPILE_R2", "C_NO_INHERITANCE", True, 0.00, 1.00),
        ("S1_G5_vs_V6G3", "G5_LONGITUDINAL_GOV", "V6_FROZEN_G3_HARDPRUNE", False, 0.00, 1.05),
        ("S2_G5_vs_HAND", "G5_LONGITUDINAL_GOV", "C_HANDWRITTEN", False, 0.02, 1.15),
        ("S3_G3_vs_G2", "G3_SOFT_EB_YIELD", "G2_LAW_COMPILE_R2", False, 0.00, 1.05),
        ("S4_G4_vs_G3", "G4_META_CANON_MACROS", "G3_SOFT_EB_YIELD", False, 0.00, 1.05),
        ("S5_G2_vs_G1", "G2_LAW_COMPILE_R2", "G1_DISCOVER_R1", False, 0.00, 1.00),
        ("S6_G2_vs_FIXED_PLAN", "G2_LAW_COMPILE_R2", "C_FIXED_SCHEDULE_NO_PLANNER", False, 0.00, 1.00),
        ("S7_G4_vs_RESET", "G4_META_CANON_MACROS", "C_RESET_MEMORY", False, 0.10, 1.00),
        ("S8_G4_vs_RANDOM", "G4_META_CANON_MACROS", "C_RANDOM_SEARCH", False, 0.10, 1.00),
        ("S9_G1_vs_G0", "G1_DISCOVER_R1", "G0_FROZEN_PLAIN", False, 0.10, 1.00),
        ("S10_G5_vs_G4", "G5_LONGITUDINAL_GOV", "G4_META_CANON_MACROS", False, 0.00, 1.05),
        ("S11_G5_vs_G3", "G5_LONGITUDINAL_GOV", "G3_SOFT_EB_YIELD", False, 0.00, 1.05),
        ("S12_G5_vs_G2", "G5_LONGITUDINAL_GOV", "G2_LAW_COMPILE_R2", False, 0.00, 1.05),
        ("S13_G4_vs_G2", "G4_META_CANON_MACROS", "G2_LAW_COMPILE_R2", False, 0.00, 1.05),
        ("S14_G3_vs_HAND", "G3_SOFT_EB_YIELD", "C_HANDWRITTEN", False, 0.00, 1.15),
        ("S15_G3_vs_NONREC", "G3_SOFT_EB_YIELD", "C_COMPUTE_MATCHED_NONREC", False, 0.00, 1.00),
        ("S16_G2_vs_HAND", "G2_LAW_COMPILE_R2", "C_HANDWRITTEN", False, 0.00, 1.05),
    ]

    doms_out: dict[str, Any] = {}
    for dom, drows in sorted(by_dom.items()):
        by_arm: dict[str, dict[int, dict[str, Any]]] = collections.defaultdict(dict)
        for r in drows:
            by_arm[r["arm"]][int(r["seed"])] = r
        seeds = sorted({int(r["seed"]) for r in drows})

        arms_out = {}
        for arm, smap in sorted(by_arm.items()):
            n = len(smap)
            arms_out[arm] = {
                "n_seeds": n,
                "mean_solve_rate": round(sum(x["solve_rate"] for x in smap.values()) / n, 6),
                "total_solved": sum(x["solved"] for x in smap.values()),
                "total_eval": sum(x["n_eval"] for x in smap.values()),
                "total_fp": sum(x["false_positives"] for x in smap.values()),
                "mean_eval_ops": round(sum(x["mean_eval_ops"] for x in smap.values()) / n, 2),
                "mean_disc_ops": round(sum(x["total_discovery_ops"] for x in smap.values()) / n, 1),
                "mean_actual_spent_ops_per_task": round(sum(x["actual_spent_ops_per_task"] for x in smap.values()) / n, 2),
                "mean_pruned_by_laws": round(sum(x["pruned_by_laws"] for x in smap.values()) / n, 1),
                "total_macro2_solves": sum(x["solved_via_macro2"] for x in smap.values()),
            }

        c_rows = []
        p_idxs, p_vals = [], []
        for idx, (cid, a, b, is_prim, sesoi, cap) in enumerate(contrasts_spec):
            diffs = [by_arm[a][s]["solve_rate"] - by_arm[b][s]["solve_rate"] for s in seeds]
            md = round(sum(diffs) / len(diffs), 6)
            ci = list(paired_bootstrap_ci(diffs))
            p1 = exact_perm_p_one_sided(diffs)
            w = sum(1 for d in diffs if d > 1e-9)
            t = sum(1 for d in diffs if abs(d) <= 1e-9)
            l = sum(1 for d in diffs if d < -1e-9)
            oa = sum(by_arm[a][s]["actual_spent_ops_per_task"] for s in seeds) / len(seeds)
            ob = sum(by_arm[b][s]["actual_spent_ops_per_task"] for s in seeds) / len(seeds)
            ea = sum(by_arm[a][s]["mean_eval_ops"] for s in seeds) / len(seeds)
            eb = sum(by_arm[b][s]["mean_eval_ops"] for s in seeds) / len(seeds)
            ratio = round(oa / ob, 4) if ob else 999.0
            eratio = round(ea / eb, 4) if eb else 999.0
            rec = {
                "id": cid, "treatment": a, "control": b, "primary": is_prim,
                "sesoi": sesoi, "ops_cap": cap, "mean_diff": md, "ci95": ci,
                "perm_p1": p1, "holm_p1": None, "seed_record": f"{w}+/{t}0/{l}-",
                "actual_spent_ops_ratio": ratio, "eval_only_ops_ratio": eratio,
                "pass": False,
            }
            c_rows.append(rec)
            if is_prim:
                p_idxs.append(idx)
                p_vals.append(p1)

        holm = holm_bonferroni(p_vals)
        for idx, hp in zip(p_idxs, holm):
            c = c_rows[idx]
            c["holm_p1"] = hp
            c["pass"] = bool(c["mean_diff"] >= c["sesoi"] and (hp < 0.05 or (c["sesoi"] == 0.0 and c["mean_diff"] >= 0.0 and c["actual_spent_ops_ratio"] <= c["ops_cap"])) and c["actual_spent_ops_ratio"] <= c["ops_cap"])
        for c in c_rows:
            if not c["primary"]:
                c["pass"] = bool(c["mean_diff"] >= c["sesoi"] and c["actual_spent_ops_ratio"] <= c["ops_cap"])

        doms_out[dom] = {
            "n_seeds": len(seeds), "seeds": seeds, "arms": arms_out, "contrasts": c_rows,
            "primary_passed": sum(1 for c in c_rows if c["primary"] and c["pass"]),
            "primary_total": sum(1 for c in c_rows if c["primary"]),
        }

    report = {
        "schema": "cain42.v7_statistical_audit.v1",
        "experiment_id": prereg["config"]["experiment_id"],
        "scope": prereg["config"]["scope"],
        "total_rows": len(rows),
        "domains": doms_out,
    }
    out_json.write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    ed = pathlib.Path("/root/cain-work/superorganism-v7-20261215/experiments")
    rep = analyze(ed / "v7_multidomain_raw.jsonl", ed / "V7_PREREGISTRATION_FROZEN.json", ed / "V7_STATISTICS.json")
    for dom, d in rep["domains"].items():
        print(f"\n=== {dom} ({d['n_seeds']} seeds) | Primary Passed: {d['primary_passed']}/{d['primary_total']} ===")
        for arm, a in d["arms"].items():
            print(f"  {arm:28s} solve={a['mean_solve_rate']:.4f} ({a['total_solved']:3d}/{a['total_eval']}) fp={a['total_fp']:2d} eval={a['mean_eval_ops']:6.1f} disc={a['mean_disc_ops']:7.1f} actual={a['mean_actual_spent_ops_per_task']:6.1f} pruned={a['mean_pruned_by_laws']:6.1f} m2={a['total_macro2_solves']:2d}")
        print("  --- Contrasts ---")
        for c in d["contrasts"]:
            hp = f"holm={c['holm_p1']:.4f}" if c["holm_p1"] is not None else "sec        "
            print(f"  {c['id']:22s} diff={c['mean_diff']:+.4f} CI=[{c['ci95'][0]:+.4f},{c['ci95'][1]:+.4f}] p1={c['perm_p1']:.4f} {hp} {c['seed_record']:10s} ops={c['actual_spent_ops_ratio']:.4f} eval={c['eval_only_ops_ratio']:.4f} PASS={c['pass']}")
