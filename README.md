<!-- CAIN42-HEADLINE-SOP-2026-12-09:BEGIN -->
> *"When tasks share hidden structure, CAIN-42's improver rewrites its own search procedure and beats the strongest fixed method — including one with 4× the compute — and the gain compounds. Sealed, preregistered, failures included."*

### Second-Order Search Procedure Series: `SOP-1` → `SOP-5` (`OMEGA-000002132` – `OMEGA-000002136`, 2026-12-09)
- **SOP-3 (`OMEGA-000002134 ALLOWED`) — `SECOND_ORDER_SUPPORTED_UNDER_SHARED_STRUCTURE`:** `SHARED` `LEARN = 0.999792` vs `FIRST_ORDER = 0.762596` (`+0.2372`), `BEST_FIXED_2X = 0.775243`, **`BEST_FIXED_4X = 0.798411` (`+0.2014`)**, `RANDLINK = 0.764822`; `DRIFT` `LEARN = 0.839288` vs `BEST_FIXED_4X = 0.806020` (`+0.0333`); `NULL` `0.763238` vs `0.761654`. *(Honest limitation preserved: the drift-memory update rule in SOP-3 was human-designed.)*
- **Published negatives preserved:** `SOP-1` (`OMEGA-000002132` `NOT_SUPPORTED`), `SOP-2` (`OMEGA-000002133` `NOT_SUPPORTED`), `SOP-4` (`OMEGA-000002135` `NOT_SUPPORTED` — autonomous rule rewrite lost to random search over 1,152 rules by `-0.012`), `SOP-5` (`OMEGA-000002136` `NOT_SUPPORTED` — real-model self-notes).

**Official Hugging Face Collection:** [https://huggingface.co/collections/vicentenoriega/cain-42-public-rsi-evidence-firme-ai-corporation-6b19138bffc91c94894c448f](https://huggingface.co/collections/vicentenoriega/cain-42-public-rsi-evidence-firme-ai-corporation-6b19138bffc91c94894c448f)
<!-- CAIN42-HEADLINE-SOP-2026-12-09:END -->

<!-- PREPRINT-2026-12:BEGIN -->
## Newest Preprint Draft (arXiv / OpenReview Ready — 2026-12-09)

- **[`CAIN42_RSI_PREPRINT_2026_12.md`](./CAIN42_RSI_PREPRINT_2026_12.md)** — *Cryptographically Governed Bounded Recursive Self-Improvement: Evidence, Published Negatives, and Action-Gated Execution in CAIN-42* (includes `EXTBENCH-RSI-1` · `OMEGA-000002138`, `KSR-113`–`KSR-116K`, BibTeX, and 60-second external reproduction protocol; `Independent Reproductions: 0`).
<!-- PREPRINT-2026-12:END -->

# CAIN-42 — RSI evidence papers and open replication call

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED** · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed, paid offline review: 165 checks across 100 repositories) and [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; raw output not public yet)

This repository holds CAIN-42's bounded recursive-self-improvement write-ups. It is **not** a
claim of AGI. The results are on constructed microcosms; the strongest system fails ARC-AGI-2
(0/120); the only external reports are a paid scoped review and [Darla Brown](https://zenodo.org/records/25246277)'s signed run of the frozen KSR-81R engine. Negatives are
published with the same weight as positives.

## Independent reproduction package (published 2026-12-08)

The first standalone, executable reproduction kit is now public:
[cain-43-independent-reproduction](https://github.com/cainstudio/cain-43-independent-reproduction).
It ships the frozen KSR-81R engine, all 40 sealed raw seeds, a 14-claim
specification, an independent evaluator and a signed-attestation workflow. It runs
offline in 6–12 minutes on four cores at $0.

**One outside person reports executing it.** [Darla Brown](https://zenodo.org/records/25246277) published a signed report on 15 December
2026: 14 of 14 main checks reproduced on their own Android device. The logs and raw output
are not public yet. See
[REPRODUCTION_PACKAGE.md](REPRODUCTION_PACKAGE.md).

## Overview

- [Bounded Recursive Self-Improvement in Constructed Microcosms](paper/CAIN42_BOUNDED_RSI_2026-12-07.md)
  — the master paper: method, headline results, negatives, limitations, patent families, replication call.

## Study papers

| # | Paper | Verdict | Headline |
|---|---|---|---|
| 1 | [E270 — Quotient/Preimage Feasibility Gates](papers/e270-quotient-preimage-rsi.md) | Supported (bounded) | 316/336 vs 250 (p=3.8e-19); ARC-AGI-2 0/120 |
| 2 | [E248 — Credit-Assigned Archive AST Search](papers/e248-credit-assigned-archive-rsi.md) | Partial | 140/228 vs 127 (p=0.0155); 6/8 hypotheses |
| 3 | [KSR-16 — Free-Form Python AST RSI](papers/ksr16-freeform-ast-rsi.md) | Bounded positive | 50W/7L, 34W/14L, 28W/19L; 1/3 real patches |
| 4 | [E172 — Improving the Improvement Process](papers/e172-improving-the-improvement-process.md) | Supported (bounded) | +0.0672, CI 0.0614–0.0731 |
| 5 | [E421-D — Three-Host Distributed Verified RSI](papers/e421d-three-host-distributed-rsi.md) | Supported | 24/24 vs 5 best single host; 0 poison |
| 6 | [E437-R — Lineage Retraction and Rebuild](papers/e437r-lineage-retraction.md) | Supported | rebuild solves 24/24 affected tasks; delete-only 0/24 |
| 7 | [KSR-22 — Ultimate RSI Evolution](papers/ksr22-ultimate-rsi-negative.md) | **Negative** | 0.1920 vs 0.1789, not supported; 2/18 Holm |
| 8 | [KSR-22R — Selector-Signal Gate Fails](papers/ksr22r-selector-signal-gate-fails.md) | **Negative** | partial r −0.0686, p=0.630 |
| 9 | [LEV-1 — Level E Not Supported](papers/lev1-level-e-not-supported.md) | **Negative** | +0.013 at p=0.055; second step −0.003 |
| 10 | [LEV-2 — The Improver Does Not Improve Itself](papers/lev2-improver-not-improved.md) | **Negative** | self-rewrite −0.0161; worse than random −0.0203 |
| 11 | [KSR-96 — GAP-OP: diagnosis-conditioned synthesis](papers/ksr96-gap-op.md) | **Partial** | H1 +0.60, H9 +0.20, H10 +0.37; **H4 −0.20 vs human**, **H8 0.00** |
| 12 | [KSR-97 — Clean-room replication protocol](papers/ksr97-clean-room-protocol.md) | Design | R1–R3 internal; **R4 external, NOT OBTAINED** |
| 13 | [KSR-98 — GAP-OP-FIX: the two failures repaired](papers/ksr98-gap-op-fix.md) | **Fix confirmed** | H8 0.00→**+1.00**; H4 −0.20→**0.00 (tie)**; ceiling-limited elsewhere |
| 14 | [KSR-101 — CBSA-CLEAN: the wall is real](papers/ksr101-cbsa-clean.md) | **Negative for curiosity** | CBSA == G2; human +0.342; 2× compute +0.343; humans 0.85 vs G2 0.51 |
| 15 | [KSR-102 — FITDIAG: the wall was a discarded diagnosis](papers/ksr102-fitdiag.md) | **Wall broken to human ceiling** | piecewise 0.037→0.658; bitwise 0→0.996; DIAG == HUMAN (0.842); no compounding |
| 16 | [KSR-103 — BOUNDARY-SHIFT: validation beats the fixed human map](papers/ksr103-boundary-shift.md) | **Narrow win** | DIAG_VAL **0.9958** vs human/train/G2/2× **0.0000**; hidden breakpoint; no external |
| 17 | [KSR-104 — FAIR-VAL + AMBIGUITY](papers/ksr104-fair-val-ambiguity.md) | **Separates the claims** | Human with validation **0.929** vs engine **0.996** (gap collapses); learned prior **0.863** vs **0.000**; random prior **0 vs 0** |
| 18 | [KSR-105 — BUCKET-PRIOR: the gap is a model-class gap](papers/ksr105-bucket-prior.md) | **Fair comparison** | Bucket prior +0.990 vs global; **human with same split ties 0.000**; bitwise +1.000; verifier 36/36 |
| 19 | [KSR-108 — G2/G3 under a noisy regime](papers/ksr108-g2g3-regime.md) | **Partial second-order** | Full update G2 +0.025 (n.s.); **meta-step G3 +0.071 over G2, +0.096 over G1**; no compounding |
| 20 | [KSR-110 — KALMAN-TRUST: the filter learns the base, the substrate has no headroom](papers/ksr110-kalman-trust.md) | **Negative for compounding** | Kalman converges to base-oracle 0.1159; no gain over fixed step; no rise |
| 21 | [KSR-111 — SCHEDULE-LEARN: the curve rose](papers/ksr111-schedule-learn.md) | **Compounding supported** | Learnable 2-cycle: **+0.099 late−early (p=2.9e-7)**; G5 beats G4/G3; **random schedule ties** |
| 22 | [KSR-112 — PERIOD-DETECT: 4-cycles and the growing-period boundary](papers/ksr112-period-detect.md) | **Partial** | 4-cycle compounding **+0.125**; switch recovery **+0.083**; growing period **not supported**; cold start costs H1/H5 |


## Independent execution

- [KSR-105 clean-room runner](ksr105/CLEAN_ROOM.md) — no CAIN imports, CPython 3.10+;
  `--selftest`, `--verify` (reproduces 0.9896 / 1.0000), `--fresh` (fresh seeds).
- [Canonical external-review status](review/EXTERNAL_REVIEW_STATUS.json) — 1 signed scoped
  attestation (Amanda, paid; independence not established). This file predates [Darla Brown](https://zenodo.org/records/25246277)'s signed KSR-81R run.

## Evidence briefs and catalog

- [40 auto-derived evidence briefs](papers/BRIEFS.md) — one per signed snapshot, most recent with a
  real headline first. A brief reproduces the snapshot's own verdict and headline; it is not a full
  paper and does not upgrade a negative.
- [Complete catalog](papers/CATALOG.md) — every one of the 619 signed snapshots that carries a
  verdict and a status line, listed with that verdict. Negatives sit beside positives.

Regenerate with:

```bash
python3 scripts/generate_evidence_briefs.py --snapshots /path/to/clawx-site --out . --all-useful
```

Watch for new seals and republish automatically (every 15 minutes; add `--publish` to commit
and push):

```bash
python3 scripts/watch_new_seals.py --snapshots /path/to/clawx-site --repo . --interval 900
```

## Replication

- [REPLICATION_CALL.md](REPLICATION_CALL.md) — what to run, what counts as a reproduction or a falsification.
- Public evidence index: <https://clawx.click/evidence/>
- Reviewer entry point: <https://clawx.click/review-rsi.html>

Every number links to a signed bundle with a standalone verifier. A clean failure is as useful as
a reproduction; both will be linked.

## The patent program

Five mechanism families, none filed yet: an installation gate (PP-08), mission-epoch swarm
coordination (PP-09), a governed self-modification lifecycle (PP-10), a long-horizon trajectory
firewall (PP-11), and behaviour-keyed recall of learned skills (PP-12). We deliberately do **not**
claim "AGI", "RSI" or "superorganism" as an invention: a patent needs a specific mechanism.

## Licence

Text: CC BY 4.0. Code snippets: MIT. See [LICENSE](LICENSE).
