# KSR-97 — CLEAN-ROOM REPLICATION PROTOCOL FOR KSR-96

**Campaign:** `KSR-97` · **Project:** CAIN-43 VISION
**Status:** `FROZEN DESIGN — NOT YET EXECUTED`
**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTIONS: 0`

## 0. Why this campaign exists

KSR-93, KSR-94 and KSR-96 all end at the same wall: **zero unaffiliated reviewers and zero
independent reproductions.** KSR-96 adds two bounded failures that a reviewer must see first:
`H4_vs_human_designed` is **INFERIOR** (−0.20) and `H8_transfer_unseen_constructor` is
**IDENTICAL** (0.00, p = 1.0). More internal campaigns cannot fix either the wall or the failures.

KSR-97 is therefore **not a new capability claim.** It is the infrastructure that makes an
independent verdict possible: a clean-room package that re-derives the four decisive KSR-96 tests
without importing CAIN code, a pre-committed tolerance, tamper tests, and an attestation protocol.

**KSR-97 does not establish AGI, RSI or Level E. It does not seal anything. It cannot manufacture
an external reviewer.**

## 1. Research question

Can an unaffiliated reviewer, starting from a clean copy and none of CAIN's engine code, re-derive
the decisive KSR-96 outcomes — **H1** capability, **H4** human-designed superiority, **H8**
unseen-constructor transfer, and **H10** compounding — within a pre-specified tolerance, and can
the package reject a tampered result?

## 2. Deliverables

1. **Reviewer-owned task generator.** Written outside `experiments/ksr96/`, no CAIN imports,
   deterministic from a published seed list, frozen by SHA-256 before execution.
2. **Clean-room evaluator.** Independent implementation of the arms needed for H1, H4, H8 and H10:
   `FROZEN_G0`, `HUMAN_DESIGNED`, `FULL_G2`, and the late/early generations. No shared helper code.
3. **Expected-outcome register.** The KSR-96 values and a two-sided tolerance fixed before the
   reviewer runs: H1 +0.60, H4 −0.20, H8 0.00, H10 +0.37, on the pooled held-out scale.
4. **Tamper suite.** At least 12 mutations (flip a verdict, swap an arm label, truncate a curve,
   alter a seed, forge an admission record); the verifier must reject every one.
5. **Attestation template.** What the reviewer ran, what they did not run, the environment, the
   date, and the result — signed by the reviewer, not by CAIN.
6. **Public invitation.** A reviewer registry and a discussion thread; no claim of review until a
   signed attestation exists.

## 3. Hypotheses

| ID | Hypothesis | Pass | Falsifier |
|---|---|---|---|
| R1 | The clean-room package runs from a clean copy with zero CAIN imports and exit 0 | exit 0; import scan empty | any CAIN import or non-zero exit |
| R2 | The clean-room package reproduces H1, H4, H8, H10 within tolerance | every value inside the pre-committed band | any value outside the band |
| R3 | The verifier rejects every tampered result | 12/12 rejected | any tamper accepted |
| R4 | An unaffiliated reviewer signs an attestation | a signed attestation exists | **0 today; not obtainable by CAIN** |

R1–R3 are internal checks CAIN can run. **R4 is external by construction.** No local result can
change R4; only an unaffiliated person can.

## 4. Decision rules

- R1–R3: run once, publish every outcome. A failure is a result.
- R2: if the clean-room reproduction does not match, the finding is **`KSR-96_NOT_REPRODUCED`**,
  and that is published with the same prominence as a match.
- R4: reported as `NOT OBTAINED` until a signed attestation exists. Never inferred, never simulated.
- No seal is applied to this campaign unless the canonical authorization process approves it.

## 5. What counts as independent reproduction

An unaffiliated researcher:
1. obtains the package and the seed list;
2. runs it without CAIN engine code or private keys;
3. obtains the four decisive values within tolerance;
4. signs an attestation naming what was and was not reviewed.

A passing internal clean-room run is **not** independent reproduction. It is a precondition.

## 6. Declared limitations (before execution)

- The substrate remains a constructed microcosm (unary maps on Z/257).
- The constructor grammar remains human-supplied.
- The clean-room package re-implements only the decisive tests, not the full 12-arm campaign.
- No external reviewer exists at the time of writing; R4 is `NOT OBTAINED`.
- The same team wrote both the original and the clean-room package; independence is established by
  the reviewer, not by us.

## 7. Reporting rule

Publish R1–R3 whatever they show. Publish R4 only as `NOT OBTAINED` or as a signed attestation.
Do not describe this campaign as a replication. It is a replication **protocol**.
