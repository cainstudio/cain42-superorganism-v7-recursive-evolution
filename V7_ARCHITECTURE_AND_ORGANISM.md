# CAIN-42 Superorganism V7 — Architecture, Organism Roles & V6 Weakness Remediations (Sections 5 & 9)

**Standing Scientific Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external scientific replications: 0`

## 1. Architectural Evolution: V6 (`15540aab`) → V7

V7 retains every verified V6 component and introduces **five targeted, independently ablatable upgrades** directly addressing V6's 10 documented weaknesses:

| V6 Diagnosed Weakness | V7 Upgrade Implemented | How It Is Tested & Ablated |
|---|---|---|
| **A & C.** G3 hard pruning discarded useful binary inverses (`-0.0521` regression in bitvectors) | **Soft Empirical-Bayes Causal Yield Re-Ranking (`soft_eb_rank_regs`)** with shrinkage prior `(hits + 0.5)/(ops + 50.0)` — zero hard deletion of valid inverses | Head-to-head `G3_SOFT_EB_YIELD` vs `V6_FROZEN_G3_HARDPRUNE` across all 3 domains |
| **B & G.** Profiling overhead (200–465 task amortization) & 48-case flat validation cost | **Law-to-Inverse Compilation** (involutions & cancellations compile directly into exact inverses without enumerative re-search) + **2-Stage Early-Exit Adversarial Validation** (8 fast boundary tests first; rejects bad candidates in `3–9 ops` vs `144 ops`) + lean `4`-task micro-probe | Itemized `V7Ledger` comparing `G2/G3/G4` vs `G1`, `V6_FROZEN_G3_HARDPRUNE`, and `C_HANDWRITTEN` |
| **D, E, F.** False-positive inflation, search-space expansion, redundant candidates | **Algebraic-Law AST Pruning** compiled into BOTH discovery & solving + **Law-Canonical `macro2` Filter** (`is_redundant_macro_pair`) | `pruned_by_laws`, `total_fp`, and `G4_META_CANON_MACROS` vs `G2`/`G3` |
| **H, I, J.** Small-sample decision error, dev overfitting, inaccurate yield estimates | **G5 Longitudinal Dev-Fold Self-Diagnosis + Verified State-Digest Rollback** (`execute_verified_rollback`) + **Zero-Overhead Online Yield Refinement** (updates soft EB ranking every 12 tasks from train-sound solutions only) | `G5_LONGITUDINAL_GOV` vs `G2`/`G3`/`G4` + `V7LineageCurator` chain + Adversarial #16 & #18 |
| **V6 Live Repro Defect.** `hash(arm_name)` caused `C_RANDOM_SEARCH` variance across `PYTHONHASHSEED` | **Process-independent SHA-256 `deterministic_seed(seed, tag)`** | 100% deterministic across all 14 arms including `C_RANDOM_SEARCH` |

## 2. Minimal 9-Role Governed Organism (`v7_engine/v7_organism.py`)

```mermaid
flowchart TD
  RD["1. ResearchDirector (Preregistration & Protected-Data Guard)"] -->|"Propose"| QG["8. QuorumGate + MCPGate + V7ResourceGovernor (2-of-3 Byzantine, Fail-Closed)"]
  QG -->|"Authorized"| AP["2. AutonomousResearchPlanner (Dynamic Equal-Budget Slot Allocator)"]
  AP --> PI["3. PrimitiveInventor (Injectivity + Laws + Law-to-Inverse + R1/R2)"]
  PI --> AF["6. AdversarialFalsifier (2-Stage Early-Exit Validator)"]
  AF -->|"Admit / Reject"| LC["7. LineageCurator (Hash-Chained G0->G5 + Checkpoints + Rollback Verifier)"]
  LC --> MO["4. MechanismOptimizer (Soft Empirical-Bayes Yield + Canonical Macros)"]
  MO --> RI["5. RecursiveImprover (G0->G5 Longitudinal Evolution + Dev Rollback)"]
  RI --> AF
  RI --> SA["9. StatisticalAuditor (Zero Engine Imports, Exact Permutation + Holm)"]
```

- **Separation of powers enforced in code:** `ResearchDirector` cannot self-approve (`DENY_SELF_APPROVAL_COLLUSION`) or bypass `MCPGate` (`DENY_FORBIDDEN_ACTION:bypass_mcpgate`). `StatisticalAuditor` imports zero engine modules.
- **No decorative agents:** `AutonomousResearchPlanner` is explicitly tested against `C_FIXED_SCHEDULE_NO_PLANNER` to verify whether dynamic allocation beats uniform budgets.
