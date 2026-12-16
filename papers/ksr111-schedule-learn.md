# KSR-111 / CAIN-43 — SCHEDULE-LEARN: the curve rose

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no · **Run:** 24 fresh seeds (11101–11124), one frozen execution, exit 0.

## Verdict: `SUPPORTED` — compounding appears when the second latent variable is a learnable schedule

The hidden base follows a 2-cycle: `(10,5)`, `(20,10)`, `(10,5)`, … G5 estimates each phase's base
from the observed deltas and **predicts the next occurrence of that phase**. Its accuracy rises from
**0.000** in generations 0–1 to **~0.10** from generation 2 onward. The late−early gain is **+0.0990**
(Holm p = 2.9e-7).

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 G5 schedule vs G4 Kalman | +0.0749 | [0.064, 0.086] | 3.7e-12 | **CONFIRMED** |
| H2 G5 vs G3 fixed | +0.0645 | [0.052, 0.076] | 4.3e-10 | **CONFIRMED** |
| **H3 G5 compounding (late−early)** | **+0.0990** | **[0.072, 0.126]** | **2.9e-07** | **CONFIRMED** |
| H4 G5 vs base oracle | −0.0267 | [−0.034, −0.019] | 4.8e-07 | non-inferior within 0.05 |
| H5 G5 vs G1 static | +0.0749 | [0.064, 0.086] | 3.7e-12 | **CONFIRMED** |
| **H6 random schedule, G5 vs G4** | **−0.0007** | **[−0.006, 0.004]** | 0.79 | **tie — the control** |

Arm means (cycle): `G1 0.0000`, `G2 0.0931`, `G3 0.0104`, `G4 0.0000`, **`G5 0.0749`**,
`BASE_ORACLE 0.1016`, `TASK_ORACLE 1.0`.

G5 curve: `0.000, 0.000, 0.083, 0.094, 0.099, 0.125, 0.104, 0.094`.

## Why the control matters

On the **random** schedule — a fresh base each generation, nothing to predict — G5 and G4 are
identical (−0.0007, p = 0.79). So the cycle-condition gain is not a generic advantage of the
schedule learner; it is the **learnability of the second latent variable**. That is the distinction
KSR-110 could not test, because its base was stationary and its noise independent.

## What "compounding" means here, precisely

- It is **convergence to a predictable schedule**, not open-ended compounding.
- The deployable ceiling is the current phase's base: `P(noise_a=0) × P(noise_b=0) = 1/9 ≈ 0.111`.
  G5 reaches ~0.10 from generation 2; the base oracle is 0.1016.
- G5 is **non-inferior** to the base oracle overall (−0.0267, within the 0.05 margin) but not equal:
  it loses the two cold generations before the cycle is learned.
- The task oracle is 1.0 only because it sees the per-task noise, which no deployable policy can
  predict.

## Disclosed pilot

The 4-seed pilot used `(2,1),(20,10)`; generation 0's base was close enough to the initial prior
that a noise match produced 0.156, flattening the curve (+0.016). The preregistration was amended
**before** the confirmatory run to `(10,5),(20,10)`, so both pre-learning generations are near zero.
The pilot is preserved as `PILOT_SCHEDULE2.json`.

## What this establishes

- **Supported:** a learnable schedule produces a rising curve; the schedule-aware learner beats the
  level-adaptive filter and the fixed step; the gain vanishes when the schedule is random.
- **Not established:** open-ended compounding, cross-domain transfer, independent reproduction
  (0), or any AGI/RSI/Level-E claim.

## Next

- A 4-cycle or a longer schedule: does the learner generalize to a new period without relearning?
- A schedule that changes its period mid-run: does the learner detect the change and re-converge?
- Open-ended compounding requires a schedule whose **complexity grows**; a fixed cycle converges.
- External: package KSR-111 for a clean-room runner; the KSR-105 runner is the current Stage-3
  template.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results.
- `RESULTS.json` — every arm, hypothesis, per-generation curve.
- Re-run: `python3 experiments/ksr111/ksr111.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer.**
