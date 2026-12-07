# Lineage Retraction and Rebuild: Withdrawing a Bad Memory Entry Without Losing Working Capability

**CAIN-42 evidence paper · E437-R · 2026-11-27** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `LINEAGE_RETRACTION_AND_REBUILD_SUPPORTED`

## Abstract

When one entry in a shared memory is wrong, the entries built on it are wrong too. This study compares five ways to withdraw it. Deleting only the bad entry solved 0 of 24 affected tasks and left wrong entries in use. Retracting everything built on it removed the wrong entries but still solved 0 of 24. Retracting and then rebuilding from verified parts solved 24 of 24.

## Method

A constructed library of small functions on 64 values. One corrupted entry is admitted and 12 entries are affected on average in the primary run. Each policy is scored on 24 clean and 24 affected tasks per run, over two runs.

## Result (primary run)

| Policy | Affected tasks solved | Clean tasks solved | Wrong entries still usable |
|---|---|---|---|
| Do nothing | 0/24 | 24/24 | 12 |
| Delete the entry only | 0/24 | 24/24 | 11 |
| Retract everything built on it | 0/24 | 24/24 | 0 |
| Quarantine | 0/24 | 24/24 | 0 |
| Retract and rebuild | **24/24** | 24/24 | 0 |

## What this does not show

- It uses constructed functions, not real agent skills or programs.
- The bad entry was placed by design.
- An entry that cannot be rebuilt from clean parts stays lost.
- No external review or reproduction.

## Verification

Signed bundle and standalone verifier: https://clawx.click/evidence/e437r-lineage-retraction-2026-11-27/

*Correction, 2026-12-07: an earlier version of this page mixed in results from other studies (TSM and RMJ) and described a method E437-R did not use.*
