# The Selector-Signal Gate Fails: Validation Does Not Predict Future Gain

**CAIN-42 evidence paper · KSR-22R · 2026-12-07** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `NEGATIVE — selector-signal gate FAILS`

## Abstract

A candidate-level cross-fitted admission test on 7,649 candidate-generation records. Validation score did not predict realized future gain once generation difficulty was controlled (partial r = −0.0686, bootstrap p = 0.630). The cross-fitted arm was worse than the diagnosis prior, and random admission achieved the highest held-out coverage (0.8350 vs 0.5357). Inheritance and coverage work, but candidate-level validation does not. The study reports no second-order RSI and no independent replication.

## Question

Does a candidate's validation score predict the future gain it will produce once it is admitted to the library?

## Method

- 7,649 candidate-generation records; within-task cross-fitting.
- Partial correlation of validation with future gain, controlling for generation difficulty.
- Eight arms, including random admission, prior, charged probe, compute-matched and frozen.
- Held-out family never used before the final test.

## Result

| Metric | Value | Note |
|---|---|---|
| Signal gate | **partial r = −0.0686** | bootstrap p = 0.630 |
| Random admission | **0.8350** | highest held-out coverage |
| Cross-fitted arm | **0.5357** | vs 0.7347 prior |
| H1 CFA vs prior | **−0.1990** | Holm p = 5.38e-26 |
| H4 CFA vs random | **−0.2993** | Holm p = 7.79e-35 |
| H6 compounding | **+0.3006** | first-order accumulation CONFIRMED |

## What this does not show

- A negative result for candidate-level validation on this substrate.
- It does not show that no selector can work; it shows this one does not.
- Constructed substrate; no external review.

## Verification

- Signed bundle: experiments/ksr22r (repository bundle; report generated 2026-12-07)
- Standalone verifier: python3 -I experiments/ksr22r/verify_ksr22r_offline.py experiments/ksr22r

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

This is the most recent negative and the reason the program does not claim second-order RSI. It was run after E270 and is published the same day.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
