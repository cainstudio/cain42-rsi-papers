# The Improver Does Not Improve Itself

**CAIN-42 evidence paper · LEV-2 · 2026-11-30** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `IMPROVER_NOT_IMPROVED`

## Abstract

A frontier-model proposer raised the level of the research process once (+0.0363 over frozen, Holm PASS), but asking the same model to rewrite its own proposer from a numeric record made it worse (−0.0161) and worse than random configuration sampling (−0.0203). A second self-rewrite remained below the first. The improver did not improve itself.

## Question

Can a proposer rewrite its own instruction and produce a better improver, rather than just a better candidate?

## Method

- Twenty-four lineages; frozen, local-search, random-config and frontier-proposer arms.
- Self-rewrite P1 and P2 compared with the unmodified proposer P0.
- Paired sign tests with Holm correction over seven hypotheses.

## Result

| Metric | Value | Note |
|---|---|---|
| P0 vs frozen | **+0.0363** | Holm PASS |
| P1 self-rewrite | **−0.0161** | worse than P0 |
| vs random configs | **−0.0203** | worse than random |
| P2 second rewrite | **0.3843** | still below P0 0.3905 |
| Verdict | **IMPROVER_NOT_IMPROVED** | — |

## What this does not show

- H1 vs local search is a near-miss (+0.0365, p = 0.00845, Holm threshold 0.00833).
- Constructed world; one model family.
- No external review.

## Verification

- Signed bundle: https://clawx.click/evidence/lev2-improver-improvement-2026-11-30/
- Standalone verifier: the bundle's own standalone verifier

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

LEV-2 is the second clean negative for the self-improving improver, and it is the study the homepage's strongest claim has to survive.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
