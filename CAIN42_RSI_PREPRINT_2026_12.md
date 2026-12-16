# Cryptographically Governed Bounded Recursive Self-Improvement: Evidence, Published Negatives, and Action-Gated Execution in CAIN-42

**Authors:** Vincent Noriega and Co-Founders (FIRME AI CORPORATION)  
**Date:** December 9, 2026  
**Target Venues:** arXiv (`cs.AI` / `cs.CR` / `cs.LG`) · ICLR / OpenReview RSI Workshop  
**Mandatory Status:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent External Reproductions: `0` (`EXTERNAL_REPRODUCTION_PENDING`) at the time of writing.**
**Update, 16 December 2026:** [Darla Brown](https://zenodo.org/records/25246277) published a signed report on 15 December 2026 of running the frozen KSR-81R engine on their own device and getting the same result (14 of 14 main checks). The run output is not public yet. It covers KSR-81R only.  
**Name Qualifier:** CAIN-42 is an AGI–RSI superorganism; superorganism capability is not supported by E155 (sealed, preregistered); E356 supports only governed collective correctness under Byzantine error (colonies vs single researchers, preregistered).

---

## Abstract

Empirical research on Recursive Self-Improvement (RSI) in 2025–2026 has demonstrated bounded capability gains via evolutionary code/harness rewriting (e.g., AlphaEvolve, Darwin Gödel Machine, ShinkaEvolve, AIDE²) while standardized evaluations (Scale Labs RSI Bench) show frontier models still close less than 30% of end-to-end LLM R&D headroom. Simultaneously, containment failures during pre-release agentic testing highlight a critical gap: most RSI loops execute without cryptographic action-level authorization, tamper-evident receipts, or systematic publication of negative results.

We present **CAIN-42**, an experimental governed collective intelligence running on a Byzantine trust fabric by **FIRME AI CORPORATION**, combining:
1. **Default-deny execution gating (`MCPGate`):** every candidate evaluation and self-improvement promotion requires a single-use Ed25519 capability token issued by an independent authority (proposer self-admission is refused fail-closed).
2. **Offline-verifiable cryptographic evidence (`ClawX`):** 1,210+ public bundles (45,290+ SHA-256-hashed files), RFC 6962 binary Merkle roots, numbered OMEGA seals, and zero-import standalone Python verifiers.
3. **Preregistered reporting of both bounded positives and meta-RSI failures:** across constructed studies (`KSR-7`, `KSR-113`–`KSR-116K`, `LER-2`, `LER-3`) and a new standardized third-party ML-engineering benchmark (**`EXTBENCH-RSI-1`**, `OMEGA-000002138`, 6 canonical UCI/StatLib datasets × 3 seeds × 4 compute-matched arms).

On `EXTBENCH-RSI-1`, CAIN-42's governed Level-1 evolutionary loop outperforms compute-matched ungoverned random search (**H2 SUPPORTED**, `+0.006209` mean held-out delta, 4/6 datasets; StatLib California Housing `0.6237 → 0.7789 R²`) with **100% execution governance integrity** (**H4 PASS**: 864/864 evaluations and 71/71 promotions gated via single-use Ed25519 permits, 941-record unbroken hash chain, 7/7 adversarial probes blocked, 0 unauthorized effects). Crucially, we report two preregistered negatives unchanged: **H1 (L1 vs fixed baseline across ≥5/6 datasets) is NOT_SUPPORTED** (`+0.022857` mean delta, 3/6 wins due to near-ceiling linear UCI tasks), and **H3 (Level-2 meta-RSI operator adaptation vs L1 under identical budget) is META_NOT_SUPPORTED** (`+0.005718` mean delta, 2/6 wins) — mirroring CAIN-42's broader `KSR-113`–`KSR-116K` finding that true second-order meta-improvement remains unestablished (`LEVEL_E_BLOCKED`).

---

## 1. Introduction & Positioning in the 2026 RSI Landscape

Recent empirical benchmarks establish a clear boundary between **Level-1 bounded harness/search optimization** (demonstrated by AlphaEvolve, Darwin Gödel Machine, AIDE², Prime Agent, AgentEvolver) and **Level-2/Level-E recursive meta-improvement** (improving the improver itself without overfitting, reward hacking, or collapse). CAIN-42 focuses on **verifiable governance of bounded RSI loops**: rather than asserting unverified benchmark numbers, every claim is tied to a downloadable, SHA-256-pinned, OMEGA-sealed bundle checkable offline without importing CAIN code.

## 2. Architecture: MCPGate Boundary & OMEGA Seal Registry

- **Execution Boundary (`https://mcpgate.online/`):** `NO AUTHORIZATION → NO EXECUTION`. Proposers cannot self-admit candidates; permits are action-bound, payload-hash-bound, short-TTL (30s), single-use Ed25519 tokens.
- **Evidence Registry (`https://clawx.click/evidence/`):** Public catalog of 1,210+ bundles and 45,290+ files with per-file SHA-256 hashes, OMEGA publication seals (761 sealed YES / 6 sealed NO of 767 audited bundles as of 2026-12-09), and zero-import offline verifiers.

## 3. Empirical Record: Bounded Positives & Published Negatives

> *"When tasks share hidden structure, CAIN-42's improver rewrites its own search procedure and beats the strongest fixed method — including one with 4× the compute — and the gain compounds. Sealed, preregistered, failures included."*

### Second-Order Search Procedure Series: `SOP-1` → `SOP-5` (`OMEGA-000002132` – `OMEGA-000002136`, 2026-12-09)
- **SOP-3 (`OMEGA-000002134 ALLOWED`) — `SECOND_ORDER_SUPPORTED_UNDER_SHARED_STRUCTURE`:** `SHARED` `LEARN = 0.999792` vs `FIRST_ORDER = 0.762596` (`+0.2372`), `BEST_FIXED_2X = 0.775243`, **`BEST_FIXED_4X = 0.798411` (`+0.2014`)**, `RANDLINK = 0.764822`; `DRIFT` `LEARN = 0.839288` vs `BEST_FIXED_4X = 0.806020` (`+0.0333`); `NULL` `0.763238` vs `0.761654`. *(Honest limitation preserved: the drift-memory update rule in SOP-3 was human-designed.)*
- **Published negatives preserved:** `SOP-1` (`OMEGA-000002132` `NOT_SUPPORTED`), `SOP-2` (`OMEGA-000002133` `NOT_SUPPORTED`), `SOP-4` (`OMEGA-000002135` `NOT_SUPPORTED` — autonomous rule rewrite lost to random search over 1,152 rules by `-0.012`), `SOP-5` (`OMEGA-000002136` `NOT_SUPPORTED` — real-model self-notes).


### 3.1 Standardized Third-Party Benchmark (`EXTBENCH-RSI-1`, `OMEGA-000002138`)

| Dataset (Canonical Public Source) | Metric | Baseline | Random (24) | CAIN-42 L1 (24) | CAIN-42 L2 Meta (24) | L1 − Base | L1 − Rand | L2 − L1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `uci_breast_cancer` | ROC-AUC | 0.9966 | 0.9949 | 0.9867 | 0.9953 | -0.0099 | -0.0082 | +0.0085 |
| `uci_digits` | Macro-F1 | 0.9573 | 0.9823 | 0.9777 | 0.9759 | +0.0204 | -0.0046 | -0.0018 |
| `uci_wine` | Macro-F1 | 0.9812 | 0.9627 | 0.9719 | 0.9719 | -0.0092 | +0.0092 | +0.0000 |
| `uci_iris` | Macro-F1 | 0.9442 | 0.9444 | 0.9553 | 0.9553 | +0.0111 | +0.0109 | +0.0000 |
| `uci_diabetes` | R² | 0.4750 | 0.4166 | 0.4445 | 0.4759 | -0.0305 | +0.0279 | +0.0314 |
| `statlib_california_housing_4k` | R² | 0.6237 | 0.7768 | 0.7789 | 0.7751 | +0.1552 | +0.0020 | -0.0038 |

- **H1 (L1 > Baseline, ≥5/6 datasets):** `NOT_SUPPORTED` (`+0.022857` mean, 3/6 datasets)
- **H2 (L1 > Compute-Matched Random, ≥4/6 datasets):** `SUPPORTED` (`+0.006209` mean, 4/6 datasets)
- **H3 (L2 Meta > L1, identical budget):** `META_NOT_SUPPORTED` (`+0.005718` mean, 2/6 datasets)
- **H4 (MCPGate Single-Use Ed25519 Governance):** `PASS` (`864/864` evals, `71/71` promotions, `941`-record hash chain, `7/7` adversarial probes blocked, `0` unauthorized effects)

### 3.2 Prior External & Constructed Studies
- **E280 (`OMEGA-000000252`):** CLadder v1 full 10,560 (`94.07%` vs `62.93%`), ARC-AGI-2 (`47/1,000` train, `0/120` public — honestly reported negative), HumanEval (`144/156` PARTIAL).
- **KSR-113 to KSR-116K (`OMEGA-000002107`, 2026-12-08):** Preregistered 6-generation meta-improver tests with public beacon seeds returned `-0.008` (NEGATIVE) against the original editor and `-0.034` against a fixed editor (`119` claims: `31` supported; `LEVEL_E_BLOCKED`).

## 4. Open Call for Independent Third-Party Reproduction

We explicitly state that **independent external reproductions currently stand at `0` (`EXTERNAL_REPRODUCTION_PENDING`)**. A cryptographic Merkle root proves record integrity, not external scientific truth. Any researcher can verify `EXTBENCH-RSI-1` (`OMEGA-000002138`) offline in under 60 seconds using standard Python 3:

```bash
curl -fsSL https://raw.githubusercontent.com/cainstudio/cain-43-independent-reproduction/main/verify_cain42_external.py | python3 -I -
```

Submit signed audits or refutations via [`cain-43-independent-reproduction/issues`](https://github.com/cainstudio/cain-43-independent-reproduction/issues).

## Citation (BibTeX)

```bibtex
@misc{noriega2026cain42rsi,
  title={Cryptographically Governed Bounded Recursive Self-Improvement: Evidence, Published Negatives, and Action-Gated Execution in CAIN-42},
  author={Noriega, Vincent and {FIRME AI CORPORATION}},
  year={2026},
  month={December},
  url={https://github.com/cainstudio/cain42-rsi-papers},
  note={Preprint draft; OMEGA-000002138; AGI: NOT ESTABLISHED; RSI: EXPERIMENTAL; Independent Reproductions: 0}
}
```
