# KSR-101 / CAIN-43 — CBSA-CLEAN: the wall is real, and bucket curiosity does not break it

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no · **Run:** 24 fresh seeds (10101–10124), one frozen execution, exit 0.
**Prereg sha256:** `367ae6753c01d763952eaa9452282a476989efec68c602f4fab47b8ed8057cb4`

## Verdict

**NEGATIVE for the curiosity intervention; the practiced-bucket wall is confirmed.**

KSR-101 exists because KSR-100/CBSA is invalid: `curiosity_order()` used a hardcoded
`CAPS` bucket→constructor table, making CBSA bit-identical to `HUMAN_DESIGNED`, and
`DOUBLE_COMPUTE` only doubled `affine` attempts. KSR-101 removes the `CAPS` term and gives
`DOUBLE_COMPUTE` the same policy with twice the attempts.

With the fix, **CBSA is exactly `G2_LEARNED`** (0.5111, identical per-family vectors). The bucket
bonus has no effect once the hardcoded map is removed.

## Results

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 curiosity vs G2 | 0.0000 | [0, 0] | 1.0 | **IDENTICAL** |
| H2 vs G3 spread | −0.0625 | [−0.072, −0.053] | 1.1e-11 | **NEGATIVE** |
| H3 vs human-designed | −0.3424 | [−0.355, −0.329] | 8.2e-25 | **INFERIOR** |
| H4 piecewise | 0.0000 | [0, 0] | 1.0 | IDENTICAL |
| H5 bitwise | 0.0000 | [0, 0] | 1.0 | IDENTICAL |
| H6 composite | 0.0000 | [0, 0] | 1.0 | IDENTICAL |
| H7 vs random | −0.0396 | [−0.070, −0.009] | 0.098 | INFORMATIVE_NULL |
| H8 vs 2× policy compute | −0.3431 | [−0.356, −0.330] | 1.6e-24 | **NEGATIVE** |
| H9 meta-curiosity | 0.0000 | [0, 0] | 1.0 | IDENTICAL |
| H10 compounding | 0.0000 | [0, 0] | 1.0 | IDENTICAL |
| H11 collective exchange | +0.1257 | [0.094, 0.157] | 1.8e-07 | **CONFIRMED** |

Arm means (pooled held-out): `FROZEN 0.178`, `COMPUTE_MATCHED 0.178`, `RANDOM 0.551`,
`NO_DIAGNOSIS 0.511`, `G2 0.511`, `CBSA 0.511`, `CBSA_META 0.511`, `NO_MEMORY 0.511`,
`G3_SPREAD 0.574`, `SHUFFLED 0.497`, `HUMAN_DESIGNED 0.854`, `DOUBLE_COMPUTE 0.854`,
`HUMAN_ORACLE 0.844`.

## The wall, in one table

| Family | G2 learned | HUMAN_DESIGNED | 2× policy compute |
|---|---:|---:|---:|
| affine | 1.000 | 1.000 | 1.000 |
| p2 | 1.000 | 1.000 | 1.000 |
| p3 | 1.000 | 1.000 | 1.000 |
| **piecewise** | **0.067** | **0.688** | **0.688** |
| **bitwise** | **0.000** | **1.000** | **1.000** |
| **composite** | **0.000** | **0.433** | **0.438** |

The improver generalizes **only within the signature buckets it practised** (affine/p2/p3).
It has no mechanism to acquire piecewise, bitwise or composite structure. The human-written
rule does, because it encodes the bucket→constructor knowledge the engine lacks.

## What this establishes

1. **Curiosity over signature buckets is not the missing mechanism.** With the hardcoded map
   removed, CBSA adds exactly nothing over G2.
2. **A human-written rule beats G2 by +0.342** on the held-out battery. This is the corrected
   form of the earlier claim: it is true on this battery, not on KSR-99's.
3. **A real 2× compute control beats G2 by +0.343.** The gain the human rule has is available to
   compute, but the learned policy does not convert compute into the new families.
4. **Collective exchange is the one positive** (+0.126): sharing across lineages helps. That is
   the only lever in this run that moved the held-out battery in the right direction.
5. **No second-order improvement and no compounding** on the held-out battery.

## Distinctness checks

- `CBSA == G2_LEARNED`: **True** (identical per-family vectors) — the intervention is inert.
- `CBSA == HUMAN_DESIGNED`: **False** — the hardcoded-map aliasing is gone.
- `G2_LEARNED == NO_MEMORY`: **True** — the learned score still does not change the order.
- `FROZEN_G0 == DOUBLE_COMPUTE`: **False** — the compute control now behaves as a control.

## What the next experiment must do

The failure is specific. The engine cannot *diagnose a new constructor family* from the training
pairs, so no amount of bucket-level exploration or memory helps. The next campaign needs:

1. **Constructor-level diagnosis:** a bitwise/XOR residual check (`x XOR y` constant), mask/shift
   tests, and piecewise breakpoint detection — so the new family is proposed from the data, not
   from a `CAPS` table.
2. **Hierarchical transfer:** share strength across buckets (partial pooling) instead of a flat
   per-bucket score, so an unseen family inherits a prior rather than starting at zero.
3. **The real compute control** (already in KSR-101) and the **arm-distinctness assertion**.
4. **External:** KSR-97 R1–R3 verifier plus one unaffiliated reviewer; R4 remains `NOT OBTAINED`.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results, inventions, run log.
- `RESULTS.json` — every arm, every hypothesis, raw per-seed rows.
- Re-run: `python3 experiments/ksr101/ksr101.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced negative
result with no external reviewer.**
