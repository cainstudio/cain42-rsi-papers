# KSR-110 / CAIN-43 — KALMAN-TRUST: the filter learns the base, but the substrate has no headroom

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**External reproductions:** `0` · **Sealed:** no · **Run:** 24 fresh seeds (11001–11024), one frozen execution, exit 0.
**Numbering:** KSR-109 was already claimed by a concurrent campaign; this uses the next free slot, KSR-110.

## Verdict: `PARTIAL` — the second latent variable is learned, but it cannot compound here

The Kalman filter estimates the observation-noise variance and sets the gain. It **converges to the
base oracle exactly** (0.1159, identical per-generation curve), which is the deployable ceiling. It
does **not** beat the fixed step, and it does **not** compound. That is not a coding failure; it is
what the substrate allows.

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 G4 Kalman vs G3 fixed | −0.0046 | [−0.017, 0.008] | 1.0 | **NOT SUPPORTED** |
| H2 G4 vs G2 full | +0.0124 | [−0.008, 0.033] | 1.0 | NOT SUPPORTED |
| H3 G4 compounding (late−early) | +0.0026 | [−0.049, 0.054] | 1.0 | **NOT SUPPORTED** |
| H4 G4 vs G1 static | +0.0033 | [−0.020, 0.027] | 1.0 | NOT SUPPORTED |
| H5 G4 vs BASE_ORACLE | 0.0000 | [−0.007, 0.007] | 1.0 | **NON-INFERIOR** (reaches the ceiling) |
| H6 random schedule, G4 vs G3 | +0.0254 | [0.014, 0.037] | 8e-04 | below SESOI; NOT SUPPORTED |

Arm means (stationary): `G1 0.1126`, `G2 0.1035`, `G3 0.1204`, `G4 0.1159`,
`BASE_ORACLE 0.1159`, `TASK_ORACLE 1.0`, `RANDOM 0.0`.

## Why there is no compounding

- The hidden base `(2,1)` is **stationary**. Once the filter has seen a few observations, the state is
  the base; the gain falls; nothing further is learnable.
- The per-task noise is **independent in each dimension**, so the deployable ceiling is the base:
  `P(noise_a = 0) * P(noise_b = 0) = 1/3 * 1/3 = 1/9 ≈ 0.111`. The measured base oracle is 0.1159.
- G4 reaches that ceiling **exactly**. There is no headroom for the second latent variable to turn
  into a rising curve. G3's 0.1204 is slightly above the ceiling by occasionally matching a noisy
  task, but the difference is not significant.
- The task oracle is 1.0 because it sees the per-task noise, which no deployable policy can predict.

## What this establishes

- **Supported:** the Kalman filter learns the observation noise and converges to the deployable
  ceiling (H5 non-inferior). The trust mechanism works.
- **Not supported:** an advantage over a fixed step (H1), or compounding (H3).
- **The condition for compounding is now specific:** the second latent variable must be
  **predictable and changing** — a base that follows a learnable schedule, or a noise scale that
  alternates — so that later generations can anticipate it. A stationary base with independent noise
  is at its information ceiling from generation 1.

## The honest answer to the belief

The curve did not rise because the experiment was designed at the noise floor, not because CAIN
failed. The next design must put a **learnable non-stationary variable** in the substrate: for
example, a base that changes on a schedule the filter can infer, so the estimate improves across
generations and the curve can actually rise. That is the experiment that can show compounding; this
one could not, by construction.

## Limitations

- Constructed microcosm; affine right regime; symmetric integer noise.
- The filter shares one variance across the two dimensions; a per-dimension filter would be a
  refinement, not a change in the ceiling.
- No external reviewer; 0 independent reproductions.
- The same team writes the task, the baselines and the engine.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results.
- `RESULTS.json` — every arm, hypothesis, per-generation curve.
- Re-run: `python3 experiments/ksr110/ksr110.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced negative result
with no external reviewer.**
