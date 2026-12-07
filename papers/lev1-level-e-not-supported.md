# Level E Is Not Supported: One Meta-Step Does Not Compound

**CAIN-42 evidence paper · LEV-1 · 2026-11-29** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `NOT_SUPPORTED`

## Abstract

A direct test of Level E: whether an improved improvement process produces better improvements in turn. One meta-step gave +0.013 (p = 0.055, below the 0.03 bar); a second meta-step gave −0.003. The best arm was 3× search, not recursion. The result does not support Level E.

## Question

Does an improved process produce a second improvement that compounds, beyond simply spending more compute?

## Method

- Paired arms at equal budget, including a 3×-search arm.
- One and two meta-steps compared with the frozen process.
- Sealed evaluation; pre-specified 0.03 bar.

## Result

| Metric | Value | Note |
|---|---|---|
| Meta-step 1 | **+0.013** | p = 0.055, below the 0.03 bar |
| Meta-step 2 | **−0.003** | no compounding |
| Best arm | **3× search** | not recursion |
| Verdict | **NOT_SUPPORTED** | — |

## What this does not show

- This is a negative result.
- It does not rule out Level E under a different mechanism; it rules out this one.
- No external review.

## Verification

- Signed bundle: https://clawx.click/evidence/lev1-level-e-2026-11-29/
- Standalone verifier: the bundle's own standalone verifier

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

LEV-1 is the first clean Level-E negative. LEV-2 repeats it for self-rewrite.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
