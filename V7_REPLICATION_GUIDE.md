# CAIN-42 Superorganism V7 — Independent Replication Guide

**Standing Scientific Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external scientific replications: 0`

Pure Python 3.10+ standard library — zero network calls, zero API keys, zero pip installs, 100% deterministic across all 14 arms (including `C_RANDOM_SEARCH` via SHA-256 seeding).

## 1. Offline Verification & Tamper Rejection (~3 seconds)
```bash
git clone https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution
cd cain42-superorganism-v7-recursive-evolution
python3 -I -B verifier/verify_v7_offline.py
python3 -I -B verifier/tamper_test.py
```

## 2. Re-Run the 20-Class Adversarial & Governance Suite (~1 second)
```bash
python3 -B adversarial/run_v7_adversarial_suite.py
```

## 3. Re-Run the Complete 18,144-Evaluation Experiment from Scratch (~6–7 min, 1 CPU, $0)
```bash
python3 experiments/run_v7_evolution.py
python3 experiments/v7_statistical_auditor.py
```

## 4. Reporting Positive or Negative Independent Replications
Publish your raw `v7_multidomain_raw.jsonl`, execution logs, environment details, deviations, and a detached Ed25519 attestation (signed with your own key) on Zenodo/OSF/GitHub and open an issue in this repository. Failures and discrepancies are published identically to confirmations.
