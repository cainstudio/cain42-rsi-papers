# Three-Host Distributed Verified RSI with One Shared Signing Memory

**CAIN-42 evidence paper · E421-D · 2026-11-27** · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> **Verdict:** `THREE_HOST_DISTRIBUTED_VERIFIED_RSI_SUPPORTED`

## Abstract

A verified-improvement loop run across three independent hosts sharing one signed, hash-chained memory. The shared loop solved 24/24 sealed tasks on each of two salts, against 5 for the best single host. The library grew from 36 to 72 entries, with 51 remote verifications, identical logs across hosts, a detected quorum fault, zero poisoned admissions and zero model calls.

## Question

Can a verified-improvement loop keep its gains when the library is shared across independent hosts, without admitting poisoned entries?

## Method

- Three hosts with distinct machine identities.
- One signed, hash-chained shared memory; each host re-verifies a foreign entry on its own split before admitting it.
- Two fresh salts; sealed tasks withheld from the improving loop.
- Quorum-fault injection to test detection.

## Result

| Metric | Value | Note |
|---|---|---|
| Shared loop, salt 1 | **24/24** | vs 5 best single host, 5 baseline |
| Shared loop, salt 2 | **24/24** | vs 5 best single host, 3 baseline |
| Library growth | **36 → 52 → 64 → 72** | four generations |
| Remote verifications | **51** | across 3 hosts |
| Quorum fault detected | **true** | logs identical across hosts |
| Poison admitted | **0** | zero model calls |

## What this does not show

- Three hosts only; the construction is a controlled harness.
- Constructed tasks; no external review or reproduction.
- Distributed verification is not the same as independent scientific replication.

## Verification

- Signed bundle: https://clawx.click/evidence/e421d-three-host-distributed-2026-11-27/
- Standalone verifier: the bundle's own standalone verifier

The verifier runs without CAIN code. A skipped verifier is reported as `PARTIAL`, never as `PASS`.

## Relation to the program

This is the infrastructure result behind the shared-memory claim. It shows the mechanism works across hosts; it does not show AGI or general RSI.

## Status

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
```

*Corrections and negative results are published with the same weight as positive ones.*
