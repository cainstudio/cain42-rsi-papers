# Improving the Improvement Process: +0.067 on Held-Out Campaigns

**CAIN-42 evidence paper · E172 · 2026-11-24** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `META_LEVEL_IMPROVEMENT_SUPPORTED (bounded)`

## Abstract

A meta-level intervention improved the process that proposes improvements, not just the candidate. Across 1,440 paired held-out observations the treated process scored 0.6088 against 0.5415 for control (+0.0672, 95% CI 0.0614–0.0731, p = 1.85e-96), replicated at +0.0773 on a fresh subset. Raising the acceptance threshold from 0.575 to 0.975 and a meta-development step moved the meta-gain from 0.0082 to 0.0778. Later, more powerful tests of second-order improvement did not confirm the stronger claim.

## Question

Does modifying the improvement process itself produce a larger held-out gain than the unmodified process, beyond candidate-level selection?

## Method

- Paired treatment/control campaigns with cluster-robust confidence intervals by campaign.
- 1,440 held-out observations for the primary hypothesis; 720 for the fresh-subset replication.
- Acceptance thresholds compared at 0.575 (baseline), 0.975 (treatment) and 0.425 (random).
- Four meta-development rounds recorded separately.

## Result

| Metric | Value | Note |
|---|---|---|
| H1 primary | **+0.0672** | CI 0.0614–0.0731; p = 1.85e-96; 984W/276L/180T |
| H2 | **+0.0552** | CI 0.0497–0.0608; p = 3.46e-75 |
| H5 fresh subset | **+0.0773** | CI 0.0692–0.0853; p = 1.25e-64 |
| Acceptance | **0.575 → 0.975** | random 0.425 |
| Meta-dev gain | **0.0082 → 0.0778** | four rounds |

## What this does not show

- This is a bounded meta-level effect, not a demonstration of compounding Level E.
- Later powered tests (LEV-1, LEV-2, ROR-2/3) did not support the stronger second-order claim.
- No external review or reproduction.

## Verification

- Signed bundle: https://clawx.click/evidence/e172-self-improved-process-2026-11-24/
- Standalone verifier: the bundle's own standalone verifier

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

E172 is the program's best evidence for first-order meta-improvement. It is exactly the claim that LEV-1 and LEV-2 later failed to extend.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
