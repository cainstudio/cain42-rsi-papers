# Lineage Retraction and Rebuild: Withdrawing a Learned Skill Without Losing Working Capability

**CAIN-42 evidence paper · E437-R · 2026-11-27** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `LINEAGE_RETRACTION_AND_REBUILD_SUPPORTED`

## Abstract

Deleting a bad learned skill is not enough: a disconnected store can restore it, a renamed copy can evade a name block, and skills built from it keep its behavior. This study tests a behavior-keyed recall with descendant retraction and rebuild. Plain merge admitted 8/8 forbidden tasks; the new merge admitted 0/8 while keeping 8/8 allowed tasks. Blocking by name let a renamed copy through 4/4. Rebuild restored 100% of affected capability; delete-only restored 0%.

## Question

Can a withdrawn skill be kept out of agent stores, including renamed copies and descendants, while preserving the working capability that depended on it?

## Method

- Skills identified by a behavior digest computed by executing them in an isolated environment, not by name or source text.
- Recall record stores the behavior digest, an epoch and a scope; merge takes the widest scope so a later record cannot narrow an earlier removal.
- Descendants are retracted and rebuilt from replacements; each rebuilt skill is re-executed and checked against the recall.
- Twenty-four episodes; two stores merged; poisoned skills injected.

## Result

| Metric | Value | Note |
|---|---|---|
| Forbidden tasks after plain merge | **8/8 admitted** | the failure mode |
| Forbidden after behavior-keyed merge | **0/8** | 8/8 allowed kept |
| Renamed copy vs name block | **4/4 through** | name blocking is insufficient |
| Capability restored by rebuild | **100%** | delete-only 0% |
| False-usable entries | **12 → 0** | lineage retraction |
| Clean rate | **1.0** | 24 episodes |

## What this does not show

- Constructed skill stores and a controlled adversarial merge.
- The behavior digest depends on the chosen input set; an input the digest does not cover is a blind spot.
- No external review or reproduction.

## Verification

- Signed bundle: https://clawx.click/evidence/e437r-lineage-retraction-2026-11-27/
- Standalone verifier: the bundle's own standalone verifier

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

This is the study behind patent family PP-12. It is a governance result, not an RSI capability result.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
