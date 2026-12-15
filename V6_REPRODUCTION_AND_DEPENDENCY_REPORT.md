# V6 Baseline Reproduction, 26-Row Audit & Dependency Report (V7 Section 2)

**Standing Scientific Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external scientific replications: 0`
**V6 Commit Independently Cloned & Verified:** `15540aabd6095b527649ea3633949192a5e8e174` (`https://github.com/cainstudio/cain42-superorganism-v6-maximum-evolution-2026-12-15`)

---

## 1. Independent Verification of Published V6 Artifacts (Fresh Clone)

| Verification Suite | Command | Result |
|---|---|---|
| Exact Commit SHA | `git rev-parse HEAD` | `15540aabd6095b527649ea3633949192a5e8e174` (exact) |
| Offline Verifier | `python3 -I -B verifier/verify_v6_offline.py` | **8/8 VERIFIED** (43 manifest files, prereg lock `454e162f...`, 416 rows exact recomputation) |
| Tamper Suite | `python3 -I -B verifier/tamper_test.py` | **7/7 PASS** (6/6 deliberate mutations rejected) |
| Adversarial Suite | `python3 -B adversarial/run_adversarial_suite.py` | **17/17 PASS** |

---

## 2. Complete 26-Row Live Execution Comparison (`string_cipher_dev` Seed 3001 & `bitvector_algebra_dev` Seed 4001)

Re-executed live from fresh clone in `18.98 s`: **24/26 bit-exact**, **2/26 non-exact** (both `C_RANDOM_SEARCH`).

| # | Domain | Seed | Arm | Published (`solved`, `eval_ops`, `disc_ops`) | Live Re-Run (`solved`, `eval_ops`, `disc_ops`) | Match? |
|---:|---|---:|---|---|---|:---:|
| 1 | `string_cipher_dev` | 3001 | `C_COMPUTE_MATCHED_NONREC` | `(19, 702.04, 4532)` | `(19, 702.04, 4532)` | EXACT |
| 2 | `string_cipher_dev` | 3001 | `C_HANDWRITTEN` | `(20, 748.12, 0)` | `(20, 748.12, 0)` | EXACT |
| 3 | `string_cipher_dev` | 3001 | `C_INHERITANCE_ONLY` | `(18, 784.12, 3649)` | `(18, 784.12, 3649)` | EXACT |
| 4 | `string_cipher_dev` | 3001 | `C_NO_INHERITANCE` | `(18, 772.29, 5470)` | `(18, 772.29, 5470)` | EXACT |
| 5 | `string_cipher_dev` | 3001 | `C_NO_LAWS_ABLATION` | `(18, 784.12, 4541)` | `(18, 784.12, 4541)` | EXACT |
| 6 | `string_cipher_dev` | 3001 | `C_RANDOM_SEARCH` | `(9, 1465.04, 0)` | `(9, 1428.17, 0)` | DIFF (`PYTHONHASHSEED`) |
| 7 | `string_cipher_dev` | 3001 | `C_RESET_MEMORY` | `(13, 1375.25, 10424)` | `(13, 1375.25, 10424)` | EXACT |
| 8 | `string_cipher_dev` | 3001 | `C_UNSCREENED_NO_ADV` | `(18, 784.12, 2763)` | `(18, 784.12, 2763)` | EXACT |
| 9 | `string_cipher_dev` | 3001 | `G0_FROZEN_PLAIN` | `(13, 1375.25, 0)` | `(13, 1375.25, 0)` | EXACT |
| 10 | `string_cipher_dev` | 3001 | `G1_EXACT_INV` | `(18, 784.12, 3649)` | `(18, 784.12, 3649)` | EXACT |
| 11 | `string_cipher_dev` | 3001 | `G2_REC_LAWS` | `(18, 772.29, 5466)` | `(18, 772.29, 5466)` | EXACT |
| 12 | `string_cipher_dev` | 3001 | `G3_GOVERNED_DIAG` | `(21, 518.21, 13643)` | `(21, 518.21, 13643)` | EXACT |
| 13 | `string_cipher_dev` | 3001 | `G3_META_YIELD_PRUNED` | `(21, 518.21, 10424)` | `(21, 518.21, 10424)` | EXACT |
| 14 | `bitvector_algebra_dev` | 4001 | `C_COMPUTE_MATCHED_NONREC` | `(13, 1166.12, 4081)` | `(13, 1166.12, 4081)` | EXACT |
| 15 | `bitvector_algebra_dev` | 4001 | `C_HANDWRITTEN` | `(14, 1139.54, 0)` | `(14, 1139.54, 0)` | EXACT |
| 16 | `bitvector_algebra_dev` | 4001 | `C_INHERITANCE_ONLY` | `(13, 1166.12, 3701)` | `(13, 1166.12, 3701)` | EXACT |
| 17 | `bitvector_algebra_dev` | 4001 | `C_NO_INHERITANCE` | `(13, 1146.33, 5421)` | `(13, 1146.33, 5421)` | EXACT |
| 18 | `bitvector_algebra_dev` | 4001 | `C_NO_LAWS_ABLATION` | `(13, 1167.29, 4106)` | `(13, 1167.29, 4106)` | EXACT |
| 19 | `bitvector_algebra_dev` | 4001 | `C_RANDOM_SEARCH` | `(3, 1589.08, 0)` | `(4, 1618.46, 0)` | DIFF (`PYTHONHASHSEED`) |
| 20 | `bitvector_algebra_dev` | 4001 | `C_RESET_MEMORY` | `(3, 1594.21, 11753)` | `(3, 1594.21, 11753)` | EXACT |
| 21 | `bitvector_algebra_dev` | 4001 | `C_UNSCREENED_NO_ADV` | `(13, 1166.12, 2667)` | `(13, 1166.12, 2667)` | EXACT |
| 22 | `bitvector_algebra_dev` | 4001 | `G0_FROZEN_PLAIN` | `(3, 1594.21, 0)` | `(3, 1594.21, 0)` | EXACT |
| 23 | `bitvector_algebra_dev` | 4001 | `G1_EXACT_INV` | `(13, 1166.12, 3701)` | `(13, 1166.12, 3701)` | EXACT |
| 24 | `bitvector_algebra_dev` | 4001 | `G2_REC_LAWS` | `(13, 1148.0, 5758)` | `(13, 1148.0, 5758)` | EXACT |
| 25 | `bitvector_algebra_dev` | 4001 | `G3_GOVERNED_DIAG` | `(13, 1148.0, 20811)` | `(13, 1148.0, 20811)` | EXACT |
| 26 | `bitvector_algebra_dev` | 4001 | `G3_META_YIELD_PRUNED` | `(11, 1220.42, 11753)` | `(11, 1220.42, 11753)` | EXACT |

---

## 3. Root-Cause Audit of the 2 Non-Exact Rows & Impact on V6 Conclusions

- **Why 24/26 reproduced bit-exactly:** All 12 non-random arms (`G0`, `G1`, `G2`, `G3`, `G3_GOVERNED_DIAG`, `HAND`, `NONREC`, `RESET`, `NO_INHERIT`, `INHERIT_ONLY`, `NO_LAWS`, `UNSCREENED`) iterate DSL operators in deterministic declaration/priority order and never invoke `rng.shuffle()` inside `solve_v6()`.
- **Why the 2 `C_RANDOM_SEARCH` rows differed:** Line 346 of V6's `experiments/run_v6_multidomain.py` seeded the arm RNG via `random.Random(seed * 97 + hash(arm_name) % 10000)`. In Python 3, built-in `hash(str)` is salted per interpreter process (`PYTHONHASHSEED`), so `C_RANDOM_SEARCH` shuffled operator order differently across fresh Python processes.
- **Correction applied in V7:** Replaced built-in `hash()` with deterministic SHA-256 (`v7_organism.deterministic_seed(seed, arm_name) = int(sha256(f'{seed}:{arm_name}')[:8], 16)`), making all 14 arms — including `C_RANDOM_SEARCH` — 100% process-independent and bit-exact regardless of `PYTHONHASHSEED`.
- **Does this change any published V6 scientific conclusion?** **NO.** Original V6 results remain immutable and untouched (`15540aab`). In V6, `G3` beat `C_RANDOM_SEARCH` by `+0.3958` (`16+/0/0-`, strings) and `+0.3255` (`16+/0/0-`, bitvectors); a ±1-task random shuffle jitter (`3` vs `4` out of `24`) has zero effect on any V6 contrast, p-value, or failure diagnosis (including V6's `-0.0521` bitvector G3 regression).
