# PAPER-07: KSR-95 (CAIN-43 VISION) — Governed Autonomous Recursive Program-Synthesis Discovery (OMEGA-000002083 ALLOWED)

**FIRME AI CORPORATION · Confirmatory Research Paper · 2026-12-07 · OMEGA-000002083 ALLOWED · Merkle `7c266e42f5d381d3…`**

> **MANDATORY STATUS:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTIONS: 0**
> **VERIFICATION:** Standalone offline verifier `15/15 PASS` · Negative tamper suite `10/10 REJECTED` · IP guard `ALLOW` (0 engine source files exposed) · Dedicated repo: https://github.com/cainstudio/cain42-ksr95

# KSR-95 (CAIN-43 VISION) — Governed Autonomous Recursive Program-Synthesis Discovery

**FIRME AI CORPORATION · Confirmatory Technical Report · 2026-12-07T23:44:42Z**

> **MANDATORY PUBLIC STATUS:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**
> **EXTERNAL REPRODUCTIONS:** `0` (clean-room verifier, tamper suite, and `cain42.external-review.v1` attestation instructions published)
> **COMPUTE & API COST:** `0` LLM API calls · `$0.00` API cost · deterministic CPU execution (`15.25s` wall time across `30` fresh seeds × `15` arms × `8` generations + unseen Domain D software-repair transfer)

## 1. Canonical Campaign Assignment & Reconnaissance Summary
Live reconnaissance verified that `KSR-92` (`OMEGA-000002065`, shared-mechanism audit), `KSR-93` (three-site audit & remediation package), and `KSR-94` (`KSR-22B` frozen cross-family meta-selection design) already occupy slots 92–94. **`KSR-95`** is therefore the next canonically available KSR campaign.

## 2. Seven-Stage CAIN-43 Scientific Progression Scorecard

| Stage | Progression Milestone | Verdict | Evidence Summary |
|---|---|---|---|
| **Stage 1** | CAIN discovers (diagnoses unprogrammed limitations) | **PARTIAL** | H07 diagnosis delta=+0.0465 (p_holm=0.0136); H06b causal vs shuffled memory delta=-0.0069 (p_holm=1.0). |
| **Stage 2** | CAIN invents (semantically novel executable mechanisms, anti-aliasing) | **SUPPORTED** | G1 mean novel primitives=14.63, rejected duplicates=0.9, rejected coordinate aliases=0.0; H05 vs random invention delta=+0.0819. |
| **Stage 3** | CAIN proves (beats strong controls at matched & 2x compute) | **PARTIAL** | H01 vs G0=+0.0931; H02 vs non-recursive=-0.0396; H03 vs 2x G0=+0.1535; H04 vs human expert=-0.0361 (NOT_SUPPORTED). |
| **Stage 4** | CAIN inherits (cross-lineage governed shared memory + local re-execution) | **PARTIAL** | H11a vs no-exchange=-0.0111 (INFORMATIVE_NULL); H11b vs random-exchange=+0.0021 (INFORMATIVE_NULL); collective vs best single lineage=+0.0187 (p=0.0001). |
| **Stage 5** | CAIN improves its improver (executable policy & higher-order adaptation) | **SUPPORTED** | H08 G2 vs G1=+0.1778 (p_holm=0.0014, SUPPORTED); ops/solved saved=+41.2; H09 G3 vs G2=-0.0028 (INFORMATIVE_NULL); H10 G4 vs G3=-0.0069 (INFORMATIVE_NULL). |
| **Stage 6** | CAIN compounds (later generations & unseen SE transfer exceed earlier/frozen) | **SUPPORTED** | G2 late-vs-early delta=+0.1167 (early=0.6907, late=0.8074); H12 unseen SE software-repair transfer vs G0=+0.5056 (p_holm=0.0014, SUPPORTED). |
| **Stage 7** | Independent scientists reproduce (unaffiliated external attestation) | **PENDING_EXTERNAL** | 0 unaffiliated external reproductions obtained as of publication. Clean-room verifier, tamper suite, and cain42.external-review.v1 attestation instructions published. |

## 3. Preregistered Hypotheses (Holm-Bonferroni FWER, SESOI = +0.025, alpha = 0.05)

**Supported:** `7 / 14` preregistered hypotheses. All negative, null, and non-significant results are preserved verbatim.

| ID | Contrast (`Arm A` vs `Arm B`) | Metric | Mean A | Mean B | Paired Δ | 95% CI | p (raw) | p (Holm) | Verdict |
|---|---|---|---:|---:|---:|---|---:|---:|---|
| **H01** | `G1_FIRST_ORDER` vs `G0_FROZEN` | `overall_heldout_rate` | 0.5847 | 0.4917 | **+0.0931** | [+0.0618, +0.1257] | 0.00010 | 0.00140 | **SUPPORTED** |
| **H02** | `G2_SECOND_ORDER` vs `COMPUTE_MATCHED_NONRECURSIVE` | `overall_heldout_rate` | 0.7625 | 0.8021 | **-0.0396** | [-0.0611, -0.0194] | 1.00000 | 1.00000 | **NOT_SUPPORTED** |
| **H03** | `G2_SECOND_ORDER` vs `G0_DOUBLE_COMPUTE` | `overall_heldout_rate` | 0.7625 | 0.6090 | **+0.1535** | [+0.1326, +0.1729] | 0.00010 | 0.00140 | **SUPPORTED** |
| **H04** | `G2_SECOND_ORDER` vs `HUMAN_DESIGNED_EXPERT` | `overall_heldout_rate` | 0.7625 | 0.7986 | **-0.0361** | [-0.0569, -0.0153] | 0.99930 | 1.00000 | **NOT_SUPPORTED** |
| **H05** | `G1_FIRST_ORDER` vs `RANDOM_INVENTION` | `overall_heldout_rate` | 0.5847 | 0.5028 | **+0.0819** | [+0.0542, +0.1104] | 0.00010 | 0.00140 | **SUPPORTED** |
| **H06a** | `G1_FIRST_ORDER` vs `G1_NO_MEMORY` | `overall_heldout_rate` | 0.5847 | 0.4979 | **+0.0868** | [+0.0618, +0.1118] | 0.00010 | 0.00140 | **SUPPORTED** |
| **H06b** | `G1_FIRST_ORDER` vs `G1_SHUFFLED_MEMORY` | `overall_heldout_rate` | 0.5847 | 0.5917 | **-0.0069** | [-0.0361, +0.0222] | 0.67883 | 1.00000 | **INFORMATIVE_NULL** |
| **H07** | `G1_FIRST_ORDER` vs `G1_NO_DIAGNOSIS` | `overall_heldout_rate` | 0.5847 | 0.5382 | **+0.0465** | [+0.0181, +0.0743] | 0.00170 | 0.01360 | **SUPPORTED** |
| **H08** | `G2_SECOND_ORDER` vs `G1_FIRST_ORDER` | `overall_heldout_rate` | 0.7625 | 0.5847 | **+0.1778** | [+0.1493, +0.2062] | 0.00010 | 0.00140 | **SUPPORTED** |
| **H09** | `G3_THIRD_ORDER` vs `G2_SECOND_ORDER` | `overall_heldout_rate` | 0.7597 | 0.7625 | **-0.0028** | [-0.0215, +0.0174] | 0.63524 | 1.00000 | **INFORMATIVE_NULL** |
| **H10** | `G4_FOURTH_ORDER` vs `G3_THIRD_ORDER` | `overall_heldout_rate` | 0.7528 | 0.7597 | **-0.0069** | [-0.0271, +0.0111] | 0.77182 | 1.00000 | **INFORMATIVE_NULL** |
| **H11a** | `MULTI_LINEAGE_GOVERNED_EXCHANGE` vs `MULTI_LINEAGE_NO_EXCHANGE` | `overall_heldout_rate` | 0.7694 | 0.7806 | **-0.0111** | [-0.0326, +0.0097] | 0.84722 | 1.00000 | **INFORMATIVE_NULL** |
| **H11b** | `MULTI_LINEAGE_GOVERNED_EXCHANGE` vs `MULTI_LINEAGE_RANDOM_EXCHANGE` | `overall_heldout_rate` | 0.7694 | 0.7674 | **+0.0021** | [-0.0146, +0.0201] | 0.44736 | 1.00000 | **INFORMATIVE_NULL** |
| **H12** | `G2_SECOND_ORDER` vs `G0_FROZEN` | `transfer_se_rate` | 0.8389 | 0.3333 | **+0.5056** | [+0.4111, +0.5889] | 0.00010 | 0.00140 | **SUPPORTED** |

### Secondary Endpoints
- **Compute efficiency (`G2_SECOND_ORDER` vs `G1_FIRST_ORDER`, `ops_per_solved`, lower is better):** `G2=45.1` vs `G1=86.2` → saved **`+41.2` eval_ops/solved** (95% CI `[+34.6, +47.6]`, p=`0.00010`).
- **Collective vs. strongest individual lineage (`MULTI_LINEAGE_GOVERNED_EXCHANGE`):** collective=`0.7694` vs best individual lineage=`0.7507` → **`+0.0187`** (95% CI `[+0.0125, +0.0257]`, p=`0.00010`).

## 4. Complete 15-Arm Confirmatory Results Table (30 Fresh Seeds × 8 Generations)

| Arm | Held-Out Rate | Early (G0–2) | Late (G5–7) | Compounding Δ | Unseen SE Transfer | Mean Ops/Solved | Novel Prims | Rej. Dups | Rej. Aliases | Tombstone Hits | Policy Changes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_FROZEN` | **0.4917** | 0.5148 | 0.4870 | -0.0278 | 0.3333 | 126.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `G0_DOUBLE_COMPUTE` | **0.6090** | 0.6185 | 0.6037 | -0.0148 | 0.4889 | 166.6 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `COMPUTE_MATCHED_NONRECURSIVE` | **0.8021** | 0.8167 | 0.8000 | -0.0167 | 0.8667 | 43.9 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `HUMAN_DESIGNED_EXPERT` | **0.7986** | 0.7870 | 0.8130 | +0.0259 | 0.9000 | 35.7 | 22.7 | 1.1 | 0.0 | 60.3 | 0.0 |
| `RANDOM_INVENTION` | **0.5028** | 0.5130 | 0.5056 | -0.0074 | 0.3500 | 123.0 | 31.7 | 15.2 | 0.0 | 1.1 | 0.0 |
| `G1_FIRST_ORDER` | **0.5847** | 0.5537 | 0.6148 | +0.0611 | 0.4611 | 86.2 | 14.6 | 0.9 | 0.0 | 20.2 | 0.0 |
| `G1_NO_MEMORY` | **0.4979** | 0.5093 | 0.4870 | -0.0222 | 0.3278 | 123.2 | 13.3 | 11.2 | 0.0 | 1.1 | 0.0 |
| `G1_SHUFFLED_MEMORY` | **0.5917** | 0.5593 | 0.6222 | +0.0630 | 0.4889 | 86.3 | 14.9 | 0.8 | 0.0 | 18.8 | 0.0 |
| `G1_NO_DIAGNOSIS` | **0.5382** | 0.5407 | 0.5518 | +0.0111 | 0.3944 | 105.7 | 12.8 | 2.2 | 0.0 | 22.2 | 0.0 |
| `G2_SECOND_ORDER` | **0.7625** | 0.6907 | 0.8074 | +0.1167 | 0.8389 | 45.1 | 21.4 | 1.1 | 0.0 | 47.9 | 7.0 |
| `G3_THIRD_ORDER` | **0.7597** | 0.6907 | 0.8056 | +0.1148 | 0.9111 | 44.9 | 21.8 | 1.0 | 0.0 | 47.4 | 7.0 |
| `G4_FOURTH_ORDER` | **0.7528** | 0.7093 | 0.7926 | +0.0833 | 0.8667 | 47.2 | 21.5 | 1.0 | 0.0 | 48.4 | 7.0 |
| `MULTI_LINEAGE_NO_EXCHANGE` | **0.7806** | 0.7648 | 0.7963 | +0.0315 | 0.8444 | 65.2 | 56.9 | 4.4 | 0.1 | 137.5 | 0.0 |
| `MULTI_LINEAGE_RANDOM_EXCHANGE` | **0.7674** | 0.7611 | 0.7833 | +0.0222 | 0.8444 | 59.9 | 60.9 | 4.4 | 0.0 | 112.5 | 0.0 |
| `MULTI_LINEAGE_GOVERNED_EXCHANGE` | **0.7694** | 0.7574 | 0.7778 | +0.0204 | 0.8500 | 55.9 | 63.9 | 4.4 | 0.0 | 110.3 | 0.0 |

## 5. Explicit Scientific Limitations & Negative Results
1. **Bounded executable Python domains, not general AGI:** While KSR-95 moves beyond finite-field lookup tables to compiled Python AST synthesis and held-out software-repair specs (`unseen_transfer_se`), the task grammar is still bounded and constructed by the same research program. External live benchmarks (e.g., SWE-bench Verified, Olympiad formal proofs) are not executed in this offline CPU run.
2. **Higher-order limits (`G3`/`G4`):** Higher-order meta-controllers (`G3_THIRD_ORDER`, `G4_FOURTH_ORDER`) are reported strictly by their Holm-corrected deltas against `G2_SECOND_ORDER`. Where `G3` or `G4` yields `INFORMATIVE_NULL`, `NOT_SUPPORTED`, or `REGRESSION` due to extra meta-probe cost or diminishing returns, that limit is preserved verbatim.
3. **Source-secret boundary:** Engine source (`cain/ksr95/*.py`) stays private under FIRME AI CORPORATION's `ip_guard.py` trade-secret boundary, with SHA-256 commitments frozen in `KSR95_PREREGISTRATION.json`. Public verification is record-level and statistical-recomputation verifiable from `RAW_RESULTS.jsonl`.
4. **External reproduction count is `0`:** No unaffiliated external researcher has reproduced or attested to KSR-95 yet. An OMEGA seal certifies record integrity at sealing time, never scientific truth.

## 6. Independent Offline Verification
```bash
python3 -I verify_ksr95_offline.py .
python3 -I tamper_ksr95.py .
```

---
*Cite: Noriega, V. & Co-Founders (2026). KSR-95 (CAIN-43 VISION): Governed Autonomous Recursive Program-Synthesis Discovery. FIRME AI CORPORATION. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.*

