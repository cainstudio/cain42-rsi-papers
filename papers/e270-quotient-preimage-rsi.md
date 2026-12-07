# Quotient/Preimage Feasibility Gates for Recursive Program Synthesis, with External Benchmark Checks

**CAIN-42 evidence paper · E270 · 2026-11-25** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `E270_QUOTIENT_PREIMAGE_AND_EXTERNAL_BENCHMARK_SUPPORTED`

## Abstract

A 14-arm, depth-8 recursive program-synthesis benchmark across nine sealed domains, adding an eighth AST module that computes exact quotient-space invariants and image-feasibility filters for many-to-one (non-invertible) operators. The full system reaches 316/336 sealed tasks against 250 for the frozen predecessor, including 36/36 against 4 on a non-invertible-operator domain. On external benchmarks it reaches 90.6% on CLadder v1 and 54/54 on a code-repair suite, while scoring 0/120 on ARC-AGI-2. Nine of nine hypotheses pass; external review was not obtained.

## Question

Does an exact quotient/preimage feasibility filter for non-invertible operators improve recursive synthesis, and does the improvement transfer zero-shot to domains it never saw?

## Method

- Three fresh committed salts; 112 tasks per salt across nine domains (six never seen during development).
- Fourteen comparison arms, including frozen champions from E262, E258, E248, E245 and E243, plus random, evolutionary, beam and compute-matched controls at equal budget.
- The preimage gate is discovered only on dev/cal salts and then applied unchanged to sealed domains.
- Every run is recorded in a signed bundle with an OMEGA seal and a standalone verifier.

## Result

| Metric | Value | Note |
|---|---|---|
| Sealed tasks | **316/336 vs 250 frozen** | Holm-adjusted p = 3.795e-19 |
| Non-invertible domain | **36/36 vs 4** | zero-shot transfer of the preimage gate |
| Hypotheses | **9/9** | 24 PASS, 2 PARTIAL, 0 FAIL |
| CLadder v1 | **1305/1440 (90.6%)** | vs 923 observed; Holm p ≈ 3.5e-96 |
| Code repair | **54/54** | external suite |
| ARC-AGI-2 | **0/120** | the system does not transfer to this benchmark |
| External review | **NOT_OBTAINED** | 0 independent reproductions |

## What this does not show

- The sealed domains are constructed microcosms; transfer is near, not general.
- ARC-AGI-2 fails completely (0/120). This is the single most important limit.
- External review is not obtained and no independent group has reproduced the result.
- The same team designed, ran and audited the study.

## Verification

- Signed bundle: https://clawx.click/evidence/e270-quotient-organism-2026-11-25/
- Standalone verifier: the bundle's own standalone verifier (python3 -I verify_*.py <bundle>)

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

This is the strongest positive result in the program and the one most in need of external replication. It does not establish AGI, and it does not establish Level E.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
