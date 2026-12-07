# Credit-Assigned Archive Recursive AST Search: A Partial Result

**CAIN-42 evidence paper · E248 · 2026-11-25** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `E248_ROBUST_RECURSIVE_INTELLIGENCE_PARTIAL`

## Abstract

An 11-arm recursive AST benchmark with credit-assigned stepping-stone archives, macro reuse and a knowledge policy, evaluated across six domains and three fresh salts. The full system reaches 140/228 sealed tasks against 127 for the strongest frozen predecessor (Holm p = 0.0155), and improves causal Bayesian model averaging to MAE 1.5712 from 1.9775. Six of eight hypotheses pass; the study explicitly reports that a recursive-intelligence breakthrough is not established.

## Question

Does credit assignment plus an archive plus macro reuse beat compute-matched frozen, greedy, random, evolutionary and beam baselines across unseen domains?

## Method

- Three strictly disjoint salts: development, calibration and sealed confirmation.
- Eleven mandatory arms at equal total evolution compute (generations × candidates per generation held constant).
- Six domains, including unseen boolean circuits, grid cellular automata, a stack VM and a shifted planning domain.
- Non-regression promotion gate on the calibration salt; sealed salts are never inspected during evolution.

## Result

| Metric | Value | Note |
|---|---|---|
| Sealed tasks | **140/228 vs 127** | strongest frozen; Holm p = 0.0155 |
| Compute-matched 2× | **128** | the gain is small against doubled search |
| Greedy scalar search | **127** | equal to the frozen predecessor |
| Causal BMA (96 worlds) | **MAE 1.5712 vs 1.9775** | Holm p = 9.08e-05 |
| Hypotheses | **6/8** | 19 PASS, 1 PARTIAL, 3 FAIL |
| Breakthrough established | **false** | the study's own field |
| External review | **NOT_COMPLETED** | 0 independent reproductions |

## What this does not show

- Three of eight hypotheses failed; the result is partial by the study's own verdict.
- The margin over a 2×-compute control is small.
- Constructed domains and near transfer only.
- No external review or reproduction.

## Verification

- Signed bundle: https://clawx.click/evidence/e248-robust-rsi-2026-11-25/
- Standalone verifier: the bundle's own standalone verifier

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

E248 is the intermediate step that E270 later extends. It is published as partial, not as a breakthrough.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
