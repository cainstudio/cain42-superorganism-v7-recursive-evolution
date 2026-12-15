# Formal External Evidence Program — Darla Brown (`10.5281/zenodo.25246277`) & Two-Lab Replication Plan (V7 Section 4)

**Standing Scientific Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external scientific replications: 0`  
**Outreach Status:** **ALL OUTREACH DRAFTS ARE UNSENT — STRICTLY AWAITING EXPLICIT AUTHORIZATION (`NO AUTHORIZATION → NO EXECUTION`).**

---

## 1. Darla Brown External Attestation Scope (`10.5281/zenodo.25246277`)

- **Verified Scope (Class D — Signed External Live Frozen-Engine Reproduction Attestation for KSR-81R Only):**
  - Verbatim Zenodo `ATTESTATION.json` (3,243 B, SHA-256 `07cf8e87...`) passes **11/11** in `cain-43-independent-reproduction/attestation/verify_attestation.py` (Ed25519 key `dIj50sldHD+gXRtz8M6NHG3/z/Fo2ZamemELJPeYX7c=`, non-CAIN key, all 7 engine hashes match `spec/ENGINE_SHA256.json`, commit `a33ac0a48b125eaa810ad86d9411a6718c3bc6f0`).
  - `Darla_Brown_DIGEST.sha256` (5,084 B) cryptographically matches `ATTESTATION.json`, `reproduction_dir_sha256` (`ff18ed6f...`), and `evaluation_json_sha256` (`8bcee476...`).
  - **Does NOT certify:** canonical CAIN-42, DISCOP-1/2, V6/V7, AGI, Level E, general RSI, or Class-E independent scientific replication.
- **Exact Missing Artifacts Required on Zenodo `25246277` for Full Class-D Archival Completeness:**
  1. `Darla_Brown_KSR81R_results_bundle.zip` (reported SHA-256 `101c43f071a01b60f35075b8aa920f62b825aaf77ed08adbf008341614dfb654`, 596,985 B)
  2. `results/reproduction/seed_1000.json` through `seed_1039.json` (40 raw per-seed files) + `results/reproduction/RUN_MANIFEST.json`
  3. `results/EVALUATION.json` (35,870 B) and `results/REPRODUCTION_REPORT.md` (1,565 B)
  4. `results/termux_patch.diff` (3 `os.link` → `shutil.copy2` replacements in `evaluator/adversarial_tests.py` lines 42, 56, 111)
  5. `results/run.log`, `results/evaluate.log`, `results/verify_frozen.log`, `results/adversarial.log`, `results/environment.txt`

### Draft Clarification & Optional Follow-Up Request to Darla Brown (DRAFT ONLY — NOT SENT)
> **DO NOT SEND WITHOUT EXPLICIT AUTHORIZATION.**
>
> Dear Darla,
>
> Thank you for executing the frozen KSR-81R kit on Android/Termux and publishing your signed attestation and digest at `https://zenodo.org/records/25246277`. We verified `ATTESTATION.json` (`11/11` checks passed) and confirmed exact SHA-256 consistency against `Darla_Brown_DIGEST.sha256`, and we have archived that verification record with strict Class-D scope attribution.
>
> Two brief, optional questions whenever convenient:
> 1. Zenodo record `25246277` currently holds `ATTESTATION.json` and `Darla_Brown_DIGEST.sha256`, while the zip bundle (`Darla_Brown_KSR81R_results_bundle.zip`), raw seed JSONs, `EVALUATION.json`, `REPRODUCTION_REPORT.md`, logs, and `termux_patch.diff` are not yet attached. Would you be willing to publish a Zenodo version update attaching those files so third parties can independently inspect every raw row and patch?
> 2. Would you have any interest in optionally reviewing or running our new pure-Python, zero-dependency **Superorganism V7** reproduction kit (`cain42-superorganism-v7-recursive-evolution`, ~3–5 minutes on CPU, $0, positive or negative outcomes published identically)? There is zero obligation either way.
>
> Best regards,  
> FIRME AI CORPORATION / CAIN-42 Evidence Team

---

## 2. Two-Lab Unaffiliated External Replication Program (Gate G — DRAFT ONLY, NOT SENT)

To qualify **Gate G** (Class-E independent scientific replication — document audits NEVER count):
- **Target Groups (>= 2 unaffiliated groups):**
  1. Independent academic program-synthesis / formal-methods research group (e.g., university PL/synthesis lab with no financial/employment ties to FIRME AI CORPORATION).
  2. Independent AI-evaluation / reproducibility research group or open-source verification lab (separate hardware, separate signing key, independent fresh-seed or re-implementation run).
- **Complete External Replication Package Shipped in `cain42-superorganism-v7-recursive-evolution`:**
  - Frozen pure-Python stdlib source (`v7_engine/`, `governor/`, `experiments/`) + pinned C binary hash (for DISCOP-2 bridge)
  - Exact deterministic environment spec (`Python 3.10+`, stdlib-only, zero network, zero API keys, zero pip required)
  - Deterministic task generators & fresh seed specification (`V7_PREREGISTRATION_FROZEN.json`)
  - Expected outputs (`experiments/V7_STATISTICS.json`, `experiments/v7_multidomain_raw.jsonl`)
  - Standalone zero-engine-import verifier (`verifier/verify_v7_offline.py`) + tamper suite (`verifier/tamper_test.py`) + SHA-256 `MANIFEST.sha256`
  - Failure-reporting procedure: any discrepancy, regression, or failed check is published identically alongside positive replications via GitHub Issue / Zenodo DOI + detached Ed25519 signature.
