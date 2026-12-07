# CAIN-42: AN AGI–RSI SUPERORGANISM ARCHITECTURE ON A BYZANTINE TRUST FABRIC
## Governed Shared Memory, Multi-Hour Bounded Swarms, Sealed Experimental Evidence (KSR-8 → KSR-92), Honest Limits, and Architectural IP Boundaries

**Vincent Noriega & Co-Founders · FIRME AI CORPORATION · Technical Paper v2.0.0 · 2026-12-07**

> **MANDATORY SCIENTIFIC STATUS:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REVIEW / REPRODUCTION: NOT YET OBTAINED**
> **SUPERORGANISM QUALIFIER:** Superorganism capability is **not supported by E155** (sealed, preregistered); **E356** supports only governed collective correctness under Byzantine error (colonies vs. single researchers, preregistered).
> **IP & LEGAL NOTICE:** All patent families referenced in Section 7 are **DRAFT / UNFILED** and **not yet reviewed by counsel**. Nothing is currently filed; **no "patent pending" or "patented" status is claimed.** Proprietary synthesis/search engine source (including `cain.ksr81r.engine`) is withheld as confidential trade secrets of FIRME AI CORPORATION.

---

## Abstract

We present the system architecture, sealed experimental evidence chain, negative findings, and intellectual-property boundary of **CAIN-42**, an experimental AGI–RSI superorganism built by **FIRME AI CORPORATION** on a seven-moat Byzantine trust fabric. Rather than treating autonomous AI safety as conversational prompt filtering, CAIN-42 governs the **execution channel** where agent proposals become state mutations, shared-memory writes, or self-generated modifications.

Four runtime properties distinguish the architecture: (1) **one tenant-isolated, cryptographically signed, hash-chained governed shared memory** through which every agent in a trust domain can see what every other agent is doing in real time—every action, observation, failure, refusal, conflict, and result—while a store-enforced **authority firewall** ensures memory never grants permission to act; (2) **multi-hour governed swarm missions** bounded by non-self-renewable human-signed hierarchical autonomy leases with asymmetric violation-driven downgrade and a zero-lag cross-process scoped kill-switch with signed containment receipts and M-of-N dual-key recovery; (3) **evidence-bound promotion gates** requiring a predetermined statistical boundary, a fresh held-out evaluation, and an expiring single-use certificate bound to the current evidence ledger head before any self-generated modification can touch active configuration; and (4) **independently verifiable offline evidence bundles** that report both confirmed effects and informative nulls.

Across the sealed KSR-8 → KSR-92 research line, we report bounded verified gains alongside explicit negative results: **E356** supports governed collective correctness under Byzantine error while **E155** did not support general superorganism superiority; **KSR-81R / KSR-84R** (`OMEGA-000002034`) confirms deterministic multi-arm replay (`15/16` arms bit-identical across seeds) with engine source withheld; and **KSR-92** (`OMEGA-000002065`, 2026-12-07) finds **0 shared hidden operators** across lineages while confirming **low-degree polynomial class reuse** cuts held-out discovery cost to **0.153** of per-task memorization and recording an **informative null (`+0.0091`)** for evolving vs. frozen discovery procedures. No AGI or unrestricted RSI claim is made.

---

## 1. Canonical Identity and Research Scope

**CAIN-42** is an AGI–RSI superorganism — a governed collective intelligence running on a Byzantine trust fabric. Every agent in a trust domain can see what every other AI agent is doing through one governed shared memory — every action, every record, and every result — across long-horizon governed missions, with verified writes, visible uncertainty, and no authority from memory.

All execution follows one non-bypassable control loop across CAIN-42's seven canonical moats (Trust State, Security-Context Continuity, Trust Graph, Execution Provenance & Attestation, Predictive Trust & Blast Radius, Adversarial Trust Engine, and Autonomous Trust Control Loop):

```text
AGENT PROPOSES -> CAIN DECIDES -> MCPGATE ENFORCES -> WORKER EXECUTES
-> INDEPENDENT AGENT VERIFIES -> CLAWX PRESERVES
```

Two hard architectural invariants govern every component:
1. **`NO AUTHORIZATION -> NO EXECUTION`:** Neither an agent's confidence, nor consensus across peer memory entries, nor an error/unknown state may ever evaluate to `ALLOW`.
2. **Evidence is never deleted, only superseded; negative results are published with the same seal discipline as positive results.**

---

## 2. One Governed Shared Memory: Real-Time Mutual Visibility Without Authority Leakage

Multi-agent research and engineering swarms fail in two opposite directions: isolated workers duplicate work and chase already-refuted hypotheses, while naive shared scratchpads allow one hallucinating or compromised peer to poison the entire swarm.

CAIN-42 addresses this through one tenant-scoped, append-only, Ed25519-signed, hash-chained shared memory synchronized across operating-system processes (WAL mode):
- **Mutual real-time visibility:** Every agent appends signed records of its actions, candidate evaluations, failures, lease refusals, conflicts, checkpoints, and containment receipts. Every peer agent reads from its sequence cursor (`seq > cursor`) to observe what every other agent in the trust domain is doing in real time, together with visible declared uncertainty (`confidence`) and verification state (`UNVERIFIED`, `VERIFIED`, `REJECTED`, `QUARANTINED`).
- **Explicit conflict visibility:** When two agents record conflicting values for the same key and mission, both signed entries are returned; neither is silently overwritten.
- **Strict authority firewall:** On every read, the store—not the writer—attaches `grants_authority: false`, `authority_effect: "none"`, and `executable: false`. Any action whose sole justification consists of shared-memory records is refused fail-closed (`AUTHORITY_FROM_MEMORY_REFUSED`).
- **Peer re-execution barrier in RSI swarms:** A peer's signed shared-memory record establishes *who* ran a candidate and *what* they reported, never that the candidate is true or safe to adopt. Consuming agents must locally re-execute peer candidates under their own bounded autonomy leases and matched compute budgets before adopting or submitting them for promotion.
- **Truth maintenance under retraction:** When a base fact is retracted or a compromised peer forges a derivation's support set, sampled audits miss forged claims; support-set re-execution catches both stale derivations and forged support claims.

---

## 3. Multi-Hour Governed Swarm Missions and Zero-Lag Emergency Kill-Switch

Operating autonomous swarms for hours without per-step human approval requires hard cryptographic limits and instantaneous shutdown:
- **Human-signed hierarchical autonomy leases:** Root mission leases are signed by pinned human issuer keys and specify autonomy tier (`0`–`5`), permitted action classes, wall-clock expiry, cumulative multi-dimensional budgets (`actions`, `spend_usd`, `irreversible`, `records_affected`), and rate limits. Self-issued or agent-signed leases are refused (`SELF_ISSUED_LEASE`). Child delegations must be monotonically attenuated and atomically charge all ancestor leases. Repeated refusals trigger **asymmetric automatic level downgrade** (effective tier drops automatically and caps all descendants; upward recovery requires a fresh human-signed lease). Backward clock jumps fail closed (`CLOCK_REGRESSION`).
- **Cross-process scoped kill-switch:** Operators or runtime sentinels can halt execution across four scopes (`AGENT`, `TRAJECTORY`, `SWARM`, `TENANT`). Quarantine state is persisted across processes via WAL storage (sub-50 ms target cross-process visibility), cascade-revokes all descendant leases and active capability tokens, writes an Ed25519-signed immutable `ContainmentReceipt` bound to a `causal_checkpoint_hash` directly into the shared memory so peer agents immediately observe the halt, and locks resumption behind **M-of-N administrative dual-key recovery** plus a fresh human-signed lease.

---

## 4. Promotion Gating and Evaluation Integrity for Bounded RSI

When a software agent proposes modifications to its own rules, tools, or code, conventional CI/CD gates permit stale approvals, p-hacking across many candidates, cherry-picked trial reporting, duplicate run inflation, and resurrection of removed modifications under new names.

CAIN-42 enforces four separation barriers around self-modification:
1. **Exclusive installation gate:** Candidate generators have zero write access to active configuration.
2. **Predetermined statistical boundary + fresh held-out evaluation:** A sequential boundary is fixed and committed by digest before testing; crossing candidates must pass a fresh evaluation on held-out trials not used during selection.
3. **Ledger-head-bound expiring single-use promotion certificates:** Any new ledger entry after certificate issuance implicitly invalidates the certificate without a separate revocation message; expiry, replay, tenant mismatch, or principal revocation refuses the write fail-closed.
4. **Evaluation integrity & anti-resurrection:** Pre-committed trial manifests are compared as multisets against independent evaluator execution logs; test runs require majority uniqueness admission across registry nodes; and removed modifications persist as signed behavioral-digest tombstones merged monotonically across stores.

---

## 5. Sealed Experimental Evidence Chain (Confirmed Results and Informative Nulls)

Every record below is preregistered, hash-chained, and ships with a standalone zero-dependency offline verifier. Both positive measurements and null/negative outcomes are preserved verbatim:

| Study / Line | Seal / Anchor | Key Measured Result | Honest Scope & Negative / Null Findings |
|---|---|---|---|
| **E155** | Sealed, preregistered | Colony vs. single-researcher superorganism test | **Negative:** Superorganism capability **not supported by E155**. |
| **E356** | Sealed, preregistered | Governed collective correctness under Byzantine error | Supports **only** governed collective correctness under Byzantine error — not general AGI or unrestricted RSI. |
| **KSR-20** | Sealed (`2026-12-02`) | Failure-diagnosis improver raised sealed capability `0.4071 -> 0.6063` (train) and `0.2114 -> 0.3294` (unseen); 13/16 hypotheses supported | One-generation meta-selection did **not** compound (`0.5193`); constructed algebra; not Level E. |
| **E464 (Promotion Gate & Truth Maintenance)** | Sealed (`2026-11-28`) | Simulation: fresh held-out check refused 1,200/1,200 ended-effect candidates per seed while retaining lasting gains; 10/10 gate enforcement checks pass | Simulation measurements, not deployed production security proof. |
| **KSR-81R / KSR-84R** | `OMEGA-000002034` / replay `2f10d5d8…` | Deterministic 16-arm autonomous invention & meta-improvement record; `15/16` arms bit-identical across replay seeds; 10/10 offline seal checks pass | `cain.ksr81r.engine` withheld from public source clone as confidential IP; live source replay requires private vault access. |
| **KSR-84 → KSR-90** | `OMEGA-000002042`, `2052`, `2054`, `2055`, `2056` | Failure-class diagnosis (`no_consistent_decomposition`), latent-factor repair synthesis, and compact polynomial recovery | Bounded finite-algebra domains; `KSR-83` seal denied on packaging grounds and preserved transparently. |
| **KSR-92** | `OMEGA-000002065` (`2026-12-07`) | **Class reuse CONFIRMED:** low-degree polynomial class cuts held-out discovery cost to **0.153** of memorization; carrier/arity invariance causal. Verifier 15/15, tamper 10/10. | **MOSTLY NULL:** **0** shared hidden operators across lineages (`2 of 4` KSR-91 operators were one hidden operator in two coordinate systems); evolving vs. frozen `+0.0091` (**INFORMATIVE_NULL**); does not beat strong per-task or human-designed controls; false IDs `1.43%` missed `1%` gate. |

**Public Evidence Mirrors & Offline Verifiers:**
- KSR-92 record & charts: https://cainstudio.online/ksr92.html
- KSR-92 sealed bundle & verifier: https://clawx.click/evidence/ksr92-shared-mechanism-discovery-2026-12-07/
- Full AGI–RSI Evidence Index: https://cainstudio.online/agi-evidence-index.html
- GitHub public evidence repos: https://github.com/cainstudio/CAIN-42-Superorganism · https://github.com/cainstudio/cain-42-algorithmic-rsi-evidence · https://github.com/cainstudio/cain42-ksr81r-engine-replay
- Hugging Face Space mirror: https://huggingface.co/spaces/vicentenoriega/CAIN-42

---

## 6. Verification Discipline, Limitations, and Open External Review

1. **No independent third-party audit or reproduction is claimed as completed.** An open external-review call (`cain42.external-review.v1` Ed25519 attestation schema) remains active at https://cainstudio.online/review-rsi.html. Any external attestation is recorded as verified *only* after its signed canonical JSON payload is retrieved and cryptographically verified end-to-end.
2. **Record-level vs. source-level verification:** Public bundles verify hashes, Merkle roots, seals, statistical recomputation, and tamper rejection offline with zero CAIN imports. Private engine source remains in FIRME AI CORPORATION's private vault with SHA-256 commitments in preregistrations where published.
3. **No AGI or unrestricted RSI claim:** All current results are bounded, experimental, and domain-specific. **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**

---

## 7. Architectural Intellectual Property & Multi-Family Patent Roadmap (Non-Enabling Notice)

> **Status: DRAFT / UNFILED. Not reviewed by patent counsel. Not legal advice. No "patent pending" or "patented" status is claimed.**

FIRME AI CORPORATION separates **publicly verifiable evidence** from **protected commercial architecture and trade-secret engine internals**:

- **Why pursue focused protocol patents:** Openly publishing signed evidence bundles, schemas, and standalone offline verifiers proves scientific claims without asking customers or auditors to "trust us." Pursuing targeted provisional patent filings across externally enforceable runtime governance mechanisms protects FIRME AI CORPORATION's enterprise platform without closing off public verification.
- **Targeted high-level protocol families (10 drafted/outlined unfiled provisionals `PP-01`–`PP-10` + 4–6 newly identified architecture candidates `PP-11`–`PP-16`):**
  - *Core Trust Fabric (`PP-01`–`PP-07`):* Quorum-committed authorization snapshots; monotonic goal-attenuation lattice; BFT programmable governance with static analysis; quorum-authorized kernel execution receipts; governed shared-memory fabric with authority firewall; numbered single-use authorization receipts with nonce ledger and revocation lift; Byzantine collective correctness.
  - *RSI & Multi-Hour Swarm Wave (`PP-08`–`PP-10`):* Evidence-bound expiring single-use promotion certificates; verifiable evaluation & anti-resurrection registry; multi-hour bounded autonomous swarm missions with human-signed autonomy leases, zero-lag scoped kill-switch, one mutually visible shared memory, and mandatory peer-candidate re-execution.
  - *Additional Evaluated Candidates (`PP-11`–`PP-16`):* Cross-layer untrusted-context provenance typing & exact-effect commitment; truth maintenance under retraction & forged-support re-execution; dynamic team-pair & partition-fenced registry leases; 5-layer isolated formal + execution verification oracle stack; privacy-preserving federated memory RSI; and insider-macro rebuild / covert-channel swarm defense.
- **What stays strictly Trade Secret (`ip_guard.py`):** Internal search heuristics, Micro-IR synthesis internals, `MetaStrategy` tuning, latent-factor decomposition DSLs (`cain.ksr81r.engine`, `ksr84x`, `ksr87`, `ksr92`), and empirical scaling laws are **not** targeted for patent disclosure and remain confidential trade secrets.
- **Live Community Discussion & Prior-Art Feedback:** https://github.com/cainstudio/CAIN-42-Superorganism/discussions/1
- **Public IP & Patent Roadmap:** https://cainstudio.online/ip-roadmap.html · https://clawx.click/ip-roadmap.html

---

## 8. Citation

> Noriega, V. & Co-Founders (2026). *CAIN-42: An AGI–RSI Superorganism Architecture on a Byzantine Trust Fabric — Governed Shared Memory, Multi-Hour Bounded Swarms, Sealed Experimental Evidence (KSR-8 → KSR-92), Honest Limits, and Architectural IP Boundaries* (Technical Paper v2.0.0). FIRME AI CORPORATION. Sealed latest KSR anchor: KSR-92 (`OMEGA-000002065`, Merkle `dfc7ff708cbb7c65…`).
