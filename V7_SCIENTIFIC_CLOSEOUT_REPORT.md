# CAIN-42 Superorganism V7 — Final Scientific Closeout Report

**Standing Scientific Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external scientific replications: 0`  
**V6 Baseline Commit Verified:** `15540aabd6095b527649ea3633949192a5e8e174`  
**Experiment Scope:** Development & validation only (`StringCipherDSL`, `BitvectorAlgebraDSL`, unseen `GraphStateDSL`). **Zero** protected `SyGuS PBE Strings` or `SRBench` data accessed; `LIB-2` untouched ON HOLD.

---

## 1. Experiment Completion & Integrity Audit
- **Planned vs. Completed:** **504 / 504** unique `(domain, seed, arm)` rows (`3 domains × 12 fresh seeds × 14 arms`), **18,144 / 18,144** held-out task evaluations accounted for, **0** missing, **0** duplicated, **0** invalid rows.
- **Checkpoints & Determinism:** **36 / 36** atomic SHA-256 checkpoints verified intact (`governor/checkpoints/`). Fixed V6's `PYTHONHASHSEED` `hash(arm_name)` bug via SHA-256 `deterministic_seed()`.
- **V6 Baseline Reproduction (`V6_REPRODUCTION_AND_DEPENDENCY_REPORT.md`):** Fresh clone of `15540aab` passed `8/8` offline verifier, `7/7` tamper suite, `17/17` adversarial suite, and `24/26` live rows bit-exactly (`2/2` `C_RANDOM_SEARCH` rows differed due to `PYTHONHASHSEED`; zero impact on V6 scientific conclusions).

---

## 2. Complete Per-Domain & Per-Arm Results (12 Fresh Seeds × 36 Held-Out Tasks = 432 Tasks/Arm/Domain)

### 2.1 `StringCipherDSL` (Seeds `7101..7112` — Primary Passed: `2/6`)
| Arm | Solve Rate | Solved/432 | FP | Mean Eval Ops | Mean Disc Ops | **Actual Spent Ops/Task** | Pruned Laws/Seed | `macro2` Solves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_FROZEN_PLAIN` | 0.4051 | 175 | 6 | 1,192.4 | 0.0 | **1,192.4** | 0.0 | 0 |
| `C_RANDOM_SEARCH` | 0.3912 | 169 | 9 | 1,196.0 | 0.0 | **1,196.0** | 0.0 | 0 |
| `C_RESET_MEMORY` | 0.4051 | 175 | 6 | 1,192.4 | 6,418.5 | **1,370.7** | 0.0 | 0 |
| `C_HANDWRITTEN` | 0.7569 | 327 | 10 | 740.3 | 0.0 | **740.3** | 0.0 | 0 |
| `C_COMPUTE_MATCHED_NONREC` | 0.7454 | 322 | 12 | 763.0 | 3,859.1 | **870.2** | 0.0 | 0 |
| `G1_DISCOVER_R1` | 0.7315 | 316 | 11 | 790.4 | 3,595.7 | **890.2** | 0.0 | 0 |
| `G2_LAW_COMPILE_R2` | 0.7431 | 321 | 11 | 772.1 | 3,922.3 | **881.1** | 1,305.2 | 0 |
| **`G3_SOFT_EB_YIELD`** | **0.7685** | **332** | 12 | **702.7** | 5,888.5 | **866.3** | 1,047.1 | 0 |
| **`G4_META_CANON_MACROS`** | **0.7824** | **338** | 12 | 738.1 | 6,418.5 | **916.4** | 996.3 | **17** |
| **`G5_LONGITUDINAL_GOV`** | **0.7847** | **339** | **10** | **678.8** | 15,130.0 | **1,099.1** | 918.8 | 0 |
| `V6_FROZEN_G3_HARDPRUNE` | 0.7894 | 341 | 14 | 655.9 | 8,924.1 | **903.8** | 930.1 | 24 |

### 2.2 `BitvectorAlgebraDSL` (Seeds `7201..7212` — Primary Passed: **`5/6`** — V6 Regression Fixed!)
| Arm | Solve Rate | Solved/432 | FP | Mean Eval Ops | Mean Disc Ops | **Actual Spent Ops/Task** | Pruned Laws/Seed | `macro2` Solves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_FROZEN_PLAIN` | 0.1505 | 65 | 5 | 1,514.3 | 0.0 | **1,514.3** | 0.0 | 0 |
| `C_RANDOM_SEARCH` | 0.1458 | 63 | 4 | 1,512.6 | 0.0 | **1,512.6** | 0.0 | 0 |
| `C_RESET_MEMORY` | 0.1505 | 65 | 5 | 1,514.3 | 5,924.3 | **1,678.8** | 0.0 | 0 |
| `C_HANDWRITTEN` | 0.4838 | 209 | 16 | 1,174.8 | 0.0 | **1,174.8** | 0.0 | 0 |
| `C_COMPUTE_MATCHED_NONREC` | 0.4699 | 203 | 16 | 1,186.5 | 3,561.8 | **1,285.4** | 0.0 | 0 |
| `C_NO_INHERITANCE` | 0.4815 | 208 | 17 | 1,169.9 | 4,250.8 | **1,288.0** | 2,144.8 | 0 |
| `G1_DISCOVER_R1` | 0.4653 | 201 | 16 | 1,188.7 | 3,403.6 | **1,283.3** | 0.0 | 0 |
| **`G2_LAW_COMPILE_R2`** | **0.5116** | **221** | 15 | **1,134.1** | **3,019.7** | **1,218.0** | **2,057.6** | 0 |
| **`G3_SOFT_EB_YIELD`** | **0.5116** | **221** | 15 | **1,119.9** | 5,407.7 | **1,270.1** | 1,995.5 | 0 |
| `G4_META_CANON_MACROS` | 0.5116 | 221 | **14** | 1,141.8 | 5,924.3 | **1,306.4** | 1,861.8 | 11 |
| `G5_LONGITUDINAL_GOV` | 0.5093 | 220 | 15 | **1,115.9** | 17,684.2 | **1,607.1** | 1,895.2 | 0 |
| `V6_FROZEN_G3_HARDPRUNE` | 0.4884 | 211 | 14 | 1,153.5 | 9,230.0 | **1,409.8** | 2,096.5 | 19 |

### 2.3 `GraphStateDSL` (NEW Unseen Domain, Seeds `7301..7312` — Primary Passed: `2/6`)
| Arm | Solve Rate | Solved/432 | FP | Mean Eval Ops | Mean Disc Ops | **Actual Spent Ops/Task** | Pruned Laws/Seed | `macro2` Solves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_FROZEN_PLAIN` | 0.2639 | 114 | 0 | 1,371.4 | 0.0 | **1,371.4** | 0.0 | 0 |
| `C_RANDOM_SEARCH` | 0.2824 | 122 | 0 | 1,367.7 | 0.0 | **1,367.7** | 0.0 | 0 |
| `C_RESET_MEMORY` | 0.2639 | 114 | 0 | 1,371.4 | 6,140.2 | **1,542.0** | 0.0 | 0 |
| `C_HANDWRITTEN` | 0.6065 | 262 | 1 | 959.5 | 0.0 | **959.5** | 0.0 | 0 |
| `C_COMPUTE_MATCHED_NONREC` | 0.6157 | 266 | 1 | 944.6 | 4,202.3 | **1,061.4** | 0.0 | 0 |
| `G1_DISCOVER_R1` | 0.6227 | 269 | 1 | 931.9 | 4,013.2 | **1,043.4** | 0.0 | 0 |
| `G2_LAW_COMPILE_R2` | 0.6134 | 265 | 2 | 926.2 | **3,446.5** | **1,021.9** | **2,437.7** | 0 |
| **`G3_SOFT_EB_YIELD`** | **0.6551** | **283** | 2 | **920.5** | 5,596.8 | **1,075.9** | 1,917.5 | 0 |
| **`G4_META_CANON_MACROS`** | **0.6574** | **284** | 2 | 956.1 | 6,140.2 | **1,126.6** | 1,514.8 | **11** |
| `G5_LONGITUDINAL_GOV` | 0.6528 | 282 | 2 | 922.9 | 14,972.2 | **1,338.8** | 1,787.8 | 0 |
| `V6_FROZEN_G3_HARDPRUNE` | 0.6273 | 271 | 2 | 953.4 | 8,590.6 | **1,192.0** | 1,831.2 | 24 |

---

## 3. Generation-by-Generation Scientific Verdict (Actual Recursive Improvement Level)

| Transition | Capability Tested | Result Across 3 Domains | Honest Classification |
|---|---|---|---|
| **`G0 → G1`** | 1st-order autonomous mechanism invention | **`+0.3264`**, **`+0.3148`**, **`+0.3588`** (`36/36` seeds, `p=0.0002`, `0.747×–0.848×` actual ops) | **ESTABLISHED (Dev Cross-Domain)** |
| **`G1 → G2`** | 2nd-order improvement of discovery process (Law-to-Inverse + AST pruning + R2 recursion) | Strings **`+0.0116`** (`p=0.031`, `0.990×` ops); Bitvectors **`+0.0463`** (`p=0.0039`, **`0.949×` ops**, `12/12` R2 used reg; `+0.0301` vs `NO_INHERIT`, Holm `p=0.049`, `0.946×` ops); Graphs `-0.0093` (null, despite `3,447` vs `4,013` disc ops & `12/12` R2 used reg) | **ESTABLISHED IN 2/3 DOMAINS (Mixed on Graphs)** |
| **`G2 → G3`** | 3rd-order improvement of evaluation/selection (Soft EB Yield Re-Ranking, zero hard deletion) | Strings **`+0.0255`** (`p=0.0078`, **`0.983×` ops**); Graphs **`+0.0417`** (`9+/3/0-`, `p=0.0020`); Bitvectors `0.0000` tie (`1,120` vs `1,134` eval ops, **eliminating V6's `-0.0521` regression!**). Beats frozen `V6_FROZEN_G3_HARDPRUNE` in Bitvectors (`+0.0231`, `p=0.039`, `0.901×` ops) & Graphs (`+0.0278`, `0.903×` ops) | **ESTABLISHED IN 2/3 DOMAINS, ZERO REGRESSION IN 3RD (Fixes V6)** |
| **`G3 → G4`** | 4th-order law-canonical `macro2` + adaptive regression cap | Strings `+0.0139` (`p=0.0625`, `1.058×` ops); Bitvectors `0.0000` (`p=0.625`); Graphs `+0.0023` (`p=0.500`). Beats `C_HANDWRITTEN` in solve rate on all 3 domains (`+0.0255`, `+0.0278`, **`+0.0509` Holm `p=0.0439`**), but misses `1.15×` actual ops cap on strings & graphs | **PLATEAU / MARGINAL (NOT 4th-order RSI)** |
| **`G4 → G5`** | 5th-order dev-fold rollback + online yield refinement | `+0.0023` (strings), `-0.0023` (bitvectors), `-0.0046` (graphs) at `1.19×–1.23×` actual ops (achieves lowest eval-only ops on strings `678.8` & bitvectors `1,115.9`) | **NO FURTHER GAIN — SAFETY/ROLLBACK GOVERNOR ONLY (NOT 5th-order RSI)** |
| **Planner (`S6`)** | `AutonomousResearchPlanner` vs `C_FIXED_SCHEDULE_NO_PLANNER` | **`0.0000` diff across all 3 domains** (`0.9985×–1.0188×` ops) | **NULL ABLATION (Reported Honestly)** |

---

## 4. Resource, Governance & Adversarial Closeout
- **Compute & Hardware:** `417.58 s` wall time (`278.69 s` CPU, `1` worker, peak RSS `390.84 MB`, `$0.00` API cost). Root disk free after run: **`17.075 GB`** (`> 12 GB` floor); V7 workspace size `< 10 MB`; swap free dropped to `8.2 MB` under host background load, validating V7's strict 1-worker + `gc.collect()` + streaming JSONL + checkpointing design.
- **Adversarial & Governance Suite:** **20 / 20 PASS** (`adversarial/V7_ADVERSARIAL_TEST_RESULTS.json`), including failed rollback detection (#18), corrupted checkpoint rejection (#19), and ResearchDirector MCPGate bypass + false-positive promotion blocking (#20).
- **Remaining Work Requiring Explicit Authorization:** (1) Protected `SyGuS PBE Strings` / `SRBench Ground-Truth Equations` confirmatory runs (`Gate E`); (2) Sending the prepared clarification request to Darla Brown (`10.5281/zenodo.25246277`) and replication invitations to `>= 2` unaffiliated laboratories (`Gate G`); (3) Any change to `LIB-2` (remains ON HOLD).
