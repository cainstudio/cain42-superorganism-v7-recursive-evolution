# CAIN-42 Superorganism V7 — Maximum Recursive Evolution (2026-12-15)

> **Correction (15 December 2026):** the primary-test count is 4 of 18, not 9 of 18, and bit vectors are 1/6, not 5/6. See [CORRECTION_2026-12-15.md](CORRECTION_2026-12-15.md). The original text below is unchanged.

| AGI | RSI | LEVEL E | Independent External Scientific Replications (Class E) |
|:---:|:---:|:---:|:---:|
| **NOT ESTABLISHED** | **EXPERIMENTAL** | **NOT ESTABLISHED** | **0** |

> **Governance Doctrine:** `AGENT PROPOSES → CAIN DECIDES → MCPGATE ENFORCES → SYSTEM EXECUTES → EVIDENCE REMEMBERS. NO AUTHORIZATION → NO EXECUTION.`  
> **V6 Baseline Reproduced:** [`15540aabd6095b527649ea3633949192a5e8e174`](https://github.com/cainstudio/cain42-superorganism-v6-maximum-evolution-2026-12-15) (`8/8` offline verifier, `7/7` tamper, `17/17` adversarial, `24/26` live rows bit-exact; caught & fixed V6's `PYTHONHASHSEED` `hash()` bug on `C_RANDOM_SEARCH`).  
> **Scope Notice:** Development/validation only (`StringCipherDSL`, `BitvectorAlgebraDSL`, unseen `GraphStateDSL`; 504 rows, **18,144 held-out evaluations**, 36/36 SHA-256 checkpoints intact). **Zero** protected `SyGuS`/`SRBench` data accessed; `LIB-2` remains ON HOLD; zero external outreach sent without authorization.

## Key Findings (Positives & Negatives Together)
- **Fixes V6's bitvector regression & slashes discovery compute by 35%–41%:** In `BitvectorAlgebraDSL` (`5/6` primary passed), `G2_LAW_COMPILE_R2` jumped **`+0.0463` over `G1`** (`p=0.0039`, `0.949×` actual ops, `12/12` R2 recursive inverses), and `G3_SOFT_EB_YIELD` beat frozen `V6_FROZEN_G3_HARDPRUNE` by **`+0.0231`** (`p=0.039`, `0.901×` actual ops) and `C_COMPUTE_MATCHED_NONREC` by **`+0.0417`** (`p=0.0156`, `0.988×` actual ops).
- **Transfers cold-start to unseen `GraphStateDSL`:** Discovered `24.0` algebraic laws/seed and `12/12` R2 recursive inverses (`2,438` ASTs pruned/seed); `G3_SOFT_EB_YIELD` beat `G2` (`+0.0417`, `p=0.0020`), `C_HANDWRITTEN` (`+0.0486`, `p=0.0029`), and frozen V6 (`+0.0278`, `0.903×` ops); `G4` beat `C_HANDWRITTEN` by **`+0.0509`** (Holm `p=0.0439`, missed `1.15×` actual ops cap at `1.174×`).
- **Honest recursive ceiling & negatives preserved:** `G0 → G1 → G2 → G3` shows genuine 1st-to-3rd-order discovery & selection gains, whereas **`G4` and `G5` plateaued** (NOT 4th/5th-order RSI), **`AutonomousResearchPlanner` vs fixed schedule was strictly NULL (`0.0000`)**, and **`H4` (`G4` vs `HAND`) exceeded the actual-ops cap** over `n=36` tasks (`1.11×–1.24×`).

## Start Here
- **Complete Scientific Closeout:** [`V7_SCIENTIFIC_CLOSEOUT_REPORT.md`](V7_SCIENTIFIC_CLOSEOUT_REPORT.md)
- **V6 26-Row Live Reproduction & Dependency Audit:** [`V6_REPRODUCTION_AND_DEPENDENCY_REPORT.md`](V6_REPRODUCTION_AND_DEPENDENCY_REPORT.md)
- **V7 Architecture & 9-Role Organism:** [`V7_ARCHITECTURE_AND_ORGANISM.md`](V7_ARCHITECTURE_AND_ORGANISM.md)
- **Four-Tier Novelty Registry (`0` Tier-4 claims):** [`V7_FOUR_TIER_NOVELTY_REGISTRY.json`](V7_FOUR_TIER_NOVELTY_REGISTRY.json)
- **Machine-Readable Gate A–H Ledger:** [`V7_GATE_A_H_LEDGER.json`](V7_GATE_A_H_LEDGER.json) (`A/C: PASSED`, `B/D/F/H: PARTIAL`, `E: PARTIAL_3_DEV_DOMAINS`, `G: NOT_STARTED`, Overall: `NOT_ACHIEVED`)
- **20-Class Adversarial & Governance Suite (`20/20 PASS`):** [`adversarial/V7_ADVERSARIAL_TEST_RESULTS.json`](adversarial/V7_ADVERSARIAL_TEST_RESULTS.json)
- **Darla Brown (`10.5281/zenodo.25246277`) & Two-Lab Program (Drafts Unsent):** [`external_replication/DARLA_BROWN_AND_TWO_LAB_PROGRAM.md`](external_replication/DARLA_BROWN_AND_TWO_LAB_PROGRAM.md)
- **Failures, Nulls & Limitations:** [`V7_FAILURES_AND_LIMITATIONS.md`](V7_FAILURES_AND_LIMITATIONS.md)
- **Independent Replication Guide:** [`V7_REPLICATION_GUIDE.md`](V7_REPLICATION_GUIDE.md)

## Verify Offline in 3 Seconds (Python 3.10+ stdlib only)
```bash
python3 -I -B verifier/verify_v7_offline.py
python3 -I -B verifier/tamper_test.py
```
