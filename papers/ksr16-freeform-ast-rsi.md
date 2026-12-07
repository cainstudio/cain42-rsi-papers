# Free-Form Python AST RSI with Semantic Deduplication and a Wake-Sleep Library

**CAIN-42 evidence paper · KSR-16 · 2026-12-02** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `OMEGA-000001623 ALLOWED · 8/12 Holm-supported`

## Abstract

Free-form Python AST synthesis with SymPy semantic deduplication and a wake-sleep helper library, scored on 144 held-out unseen instances against several baselines. The system wins 50/7 against baselines, 34/14 against random AST search and 28/19 against a 2×-compute control. A real git-worktree evolution of the CAIN repository produced 1 of 3 patches (1.597× geomean, all tests passing, 10/10 security refusals). Eight of twelve hypotheses survive Holm correction.

## Question

Can free-form AST synthesis plus semantic deduplication and a reused helper library beat random and compute-matched search on held-out tasks?

## Method

- 144 held-out unseen instances; separate development and confirmation sets.
- SymPy semantic deduplication pruned 54 duplicate candidates.
- A wake-sleep library retained 6 helpers across generations.
- Real repository evolution in a git worktree with the project's pytest and Hypothesis suites.
- Formal oracles: Z3, SymPy, SciPy and Hypothesis at $0 API cost.

## Result

| Metric | Value | Note |
|---|---|---|
| vs baselines | **50W / 7L** | 144 held-out instances |
| vs random AST | **34W / 14L** | equal budget |
| vs 2× compute | **28W / 19L** | the margin narrows against doubled search |
| Transfer | **0W / 0L** | no cross-family transfer |
| Repository evolution | **1/3 patches** | 1.597× geomean; 100% pytest; 10/10 security refused |
| Formal oracles | **8/8 defects caught** | $0 API |
| Holm-supported | **8/12** | four hypotheses not supported |

## What this does not show

- Only 1 of 3 real repository patches succeeded.
- Four of twelve hypotheses do not survive correction.
- The library and grammar are human-designed.
- Constructed tasks; no external review or reproduction.

## Verification

- Signed bundle: https://clawx.click/evidence/ksr16-freeform-ast-rsi-2026-12-02/
- Standalone verifier: the KSR-16 verify kit in the bundle

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

This is the strongest bounded AST result before the E-series archive work. The 2×-compute margin is the number to watch.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
