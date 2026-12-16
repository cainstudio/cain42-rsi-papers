# KSR-105 / CAIN-43 — BUCKET-PRIOR: the gap to the human is a model-class gap

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no · **Run:** 24 fresh seeds (10501–10524), one frozen execution, exit 0.
**Prereg sha256:** `d0cfd4e5b8723303dc5b0ab53177957fc1254a4887e37020eb953e9c1d6ea435`

## Verdict

**A bucket-conditioned zero-shot prior closes the gap to a global human rule — and a human given
the same bucket split ties it exactly.**

- Bucket prior vs global prior: **+0.9896** (CI 0.978–1.001, Holm 1.9e-36).
- Bucket prior vs human with a global prior: **+0.9896**.
- **Bucket prior vs human with the same bucket split: 0.0000 — exact tie.**
- Bitwise candidate portfolio vs global affine prior: **+1.0000** (Holm 2.0e-05).
- Global family: no harm (0.0000, non-inferior). Random family: both floor at 0.

The win over the global human is the **model class**, not secret information. Once the human is
given the same bucket split, the engine does not exceed it.

## Results

| Family | Arm | Accuracy |
|---|---|---:|
| bucket | **BUCKET prior** | **0.9896** |
| bucket | HUMAN_BUCKET (same split) | **0.9896** |
| bucket | GLOBAL prior / HUMAN_GLOBAL / COLD | 0.0000 |
| bitwise | **BITWISE portfolio** | **1.0000** |
| bitwise | GLOBAL / BUCKET / HUMAN | 0.0000 |
| global | GLOBAL / BUCKET | 0.9965 / 0.9965 |
| random | BUCKET / HUMAN_BUCKET | 0.0000 / 0.0000 |

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 bucket vs global | +0.9896 | [0.978, 1.001] | 1.9e-36 | **CONFIRMED** |
| H2 bucket vs human global | +0.9896 | [0.978, 1.001] | 1.9e-36 | **CONFIRMED** |
| H3 bitwise vs global | +1.0000 | [1, 1] | 2.0e-05 | **CONFIRMED** |
| H4 bucket vs human bucket | 0.0000 | [0, 0] | 1.0 | **tie — the fair comparison** |
| H5 bucket vs cold | +0.9896 | [0.978, 1.001] | 1.9e-36 | **CONFIRMED** |
| H6 global no harm | 0.0000 | [0, 0] | 1.0 | non-inferior |
| H7 random ceiling | 0.0000 | [0, 0] | 1.0 | tie at floor |

## Relation to KSR-95 H04

KSR-95 reports `G2_SECOND_ORDER` vs `HUMAN_DESIGNED_EXPERT` = **−0.0361 (NOT_SUPPORTED)**. KSR-105
does not re-run KSR-95 and does not claim to beat that expert. It shows the **mechanism** by which
the gap can close: a prior conditioned on the failure-signature bucket, plus a bitwise candidate
portfolio. On this substrate that mechanism beats a global human rule by +0.99 and ties a human
with the same bucket split. The fair claim is:

> The gap is a **model-class gap**. Give the engine the right model class and it matches a human
> with that class; give the human the same class and the engine does not exceed it.

## What this does not show

- It does not beat KSR-95's `HUMAN_DESIGNED_EXPERT` on KSR-95's substrate; that requires porting
  the bucket prior into the KSR-95 engine and re-running its human-arm comparison.
- It does not solve the multi-file software-repair benchmark; that is the next domain.
- It does not close Stage 7: external reproductions remain **0**.

## External-review kit (Stage 7 precondition, not closure)

The campaign ships the materials for an unaffiliated review; it does **not** claim one:

- `verify_ksr105_offline.py` — recomputes every test from `RESULTS.json`, checks the prereg hash,
  and imports no CAIN engine code.
- `EXTERNAL_REVIEW_PACKET.md` — clone, run the verifier, run one clean-room arm.
- `external-review.template.json` — the `cain42.external-review.v1` attestation template.
- KSR-95's public package and `verify_ksr95_offline.py` remain the reference for the same protocol:
  https://github.com/cainstudio/cain42-ksr95

**R4 remains `NOT OBTAINED` until an unaffiliated person signs. No local artefact can change that.**

## Limitations

- Constructed microcosm; four buckets; affine and bitwise right regimes.
- Human baselines are algorithms with the same data and bucket split, not humans with unlimited time.
- The bitwise portfolio is capped at 64 candidates per bucket; a larger alias set could exceed it.
- The same team writes the task, the baselines and the engine.

## Next

1. Port the bucket prior + bitwise portfolio into the KSR-95 engine and test against
   `HUMAN_DESIGNED_EXPERT` on KSR-95's own substrate.
2. Add the multi-file software-repair domain with a reviewer-owned test generator.
3. Invite one unaffiliated reviewer to run `verify_ksr105_offline.py` and one clean-room arm, then
   sign the `cain42.external-review.v1` attestation.

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer.**
