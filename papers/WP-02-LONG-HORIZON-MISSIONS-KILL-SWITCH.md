# WP-02: Whitepaper 02: Multi-Hour Autonomous Swarm Missions With Human-Bounded Leases & Zero-Lag Scoped Kill-Switch
**FIRME AI CORPORATION · Whitepaper · 2026-12-07 · Architecture Whitepaper · PP-10 (UNFILED)**

> **MANDATORY SCIENTIFIC STATUS:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REVIEW: NOT YET OBTAINED**
> **SUPERORGANISM QUALIFIER:** Superorganism capability is not supported by E155 (sealed, preregistered); E356 supports only governed collective correctness under Byzantine error (colonies vs. single researchers, preregistered).
> **IP NOTICE:** All patent families referenced remain DRAFT / UNFILED (not reviewed by counsel; no 'patent pending' or 'patented' status claimed). Proprietary engine source (including cain.ksr81r.engine) is withheld as confidential trade secrets of FIRME AI CORPORATION.

## Executive Summary
Design blueprint for running autonomous RSI swarms for hours without per-step human approval: non-self-renewable human-signed hierarchical leases, asymmetric downgrade, cross-process WAL kill-switch, and M-of-N recovery.

## 1. Bounded Autonomy Like a Purchase Order
Multi-hour missions are governed by Ed25519 human-signed autonomy leases specifying tier (`0..5`), action classes, wall-clock expiry, cumulative multi-dimensional budgets (`actions`, `spend_usd`, `irreversible`, `records_affected`), and rate limits. Self-issued leases are refused (`SELF_ISSUED_LEASE`); child delegations monotonically attenuate and atomically charge all ancestor leases; repeated violations trigger automatic asymmetric level downgrade.

## 2. Zero-Lag Cross-Process Scoped Kill-Switch
Operators or runtime sentinels can halt execution across `AGENT`, `TRAJECTORY`, `SWARM`, or `TENANT` scopes via WAL-synchronized cross-process storage (sub-50 ms target visibility), cascade-revoking all descendant leases and active tokens.

## 3. Containment Broadcast & M-of-N Recovery
Every halt emits an immutable Ed25519-signed `ContainmentReceipt` bound to a `causal_checkpoint_hash` directly into the shared memory so all peer agents immediately observe the quarantine. Resuming requires M-of-N distinct administrative recovery keys plus a fresh human-signed autonomy lease.

## Verification & Discussion Links
- Primary Evidence / Page: https://cainstudio.online/ip-roadmap.html
- Full Papers Library: https://cainstudio.online/papers.html
- GitHub Discussion #1 (Evidence & IP Roadmap): https://github.com/cainstudio/CAIN-42-Superorganism/discussions/1
- Hugging Face Space Mirror: https://huggingface.co/spaces/vicentenoriega/CAIN-42

---
*Cite: Noriega, V. & Co-Founders (2026). Whitepaper 02: Multi-Hour Autonomous Swarm Missions With Human-Bounded Leases & Zero-Lag Scoped Kill-Switch. FIRME AI CORPORATION. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REVIEW: NOT YET OBTAINED.*
