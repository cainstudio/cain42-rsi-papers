# KSR-108 / CAIN-43 — G2/G3 under a noisy hidden regime

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no · **Run:** 24 fresh seeds (10801–10824), one frozen execution, exit 0.
**Prereg sha256:** see `MANIFEST.json`. **Meta-selected step:** `alpha = 0.25`.

## Verdict: `PARTIAL` — the second-order mechanism is the *step*, not the update

The naive full update (G2) does **not** beat the frozen first-order prior at the pre-specified
SESOI. The **meta-selected partial step (G3)** does, and it also beats G2. That is a genuine
second-order result with a specific causal mechanism: **a full update overfits the noise; the
partial, meta-selected step is what improves the improver.**

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 G2 full update vs G1 | +0.0254 | [0.004, 0.047] | 0.068 | **NOT SUPPORTED** (below SESOI 0.05) |
| H2 G3 meta-step vs G2 | +0.0710 | [0.047, 0.095] | 1.2e-05 | **CONFIRMED** |
| H3 G2 vs equal compute | +0.0254 | [0.004, 0.047] | 0.068 | **NOT SUPPORTED** |
| H4 G2 compounding | +0.0104 | [−0.043, 0.064] | 0.692 | **NOT SUPPORTED** |
| H5 G3 vs G1 | +0.0964 | [0.068, 0.125] | 1.7e-06 | **CONFIRMED** |
| H6 G3 vs oracle | −0.7852 | [−0.811, −0.759] | 1.7e-26 | **INFERIOR** (oracle sees per-task noise) |

Arm means: `G1 0.1185`, `G2 0.1439`, `G3 0.2148`, `RANDOM 0.0`, `ORACLE 1.0`.

## Design

- Stationary hidden base delta `(2,1)`; each task adds independent noise in `{−1,0,1}` with
  probabilities `[0.25,0.5,0.25]`.
- **G1**: per-bucket prior `(1,1)`, no update.
- **G2**: after a failed task, set the bucket prior to that task's observed delta (step 1.0).
- **G3**: after a failed task, move by `alpha * (observed − prior)`; `alpha` is chosen from
  `{0.25,0.5,0.75,1.0}` on a separate meta-dev stream. It selected **0.25**.
- Equal-compute G1 sees the same stream and never updates; double-compute also does not update.

## The scientific finding

1. **The full update is not the improvement.** G2's last-observation update is noisy; it gains only
   +0.025 over G1, below SESOI.
2. **The meta-selected partial step is the improvement.** G3 gains +0.071 over G2 and +0.096 over G1,
   both confirmed. The mechanism is not "update more"; it is "update with the right step."
3. **Compounding is not shown** (H4 +0.010, n.s.). The gain is a level shift, not a rising curve.
4. **The oracle gap is a noise floor, not a failure of adaptation.** The oracle sees each task's
   `{−1,0,1}` noise, which is independent and unlearnable from prior tasks. The best deployable
   policy can predict only the base; G3 is near that ceiling, not near the oracle.

## Disclosed pilot

A 4-seed pilot of a **moving-base** design produced G2 = G3 = 0.078 vs oracle 1.0: a base that moves
every generation makes every past observation stale, so no update can help. The preregistration was
amended **before** the confirmatory run to the stationary-base design; the pilot file is preserved as
`PILOT_SHIFT.json`.

## What this establishes

- **Supported:** a meta-selected partial update improves a first-order prior and beats a full update
  under equal compute (H2, H5).
- **Not supported:** the naive full update alone (H1, H3), and generational compounding (H4).
- **Not established:** independent reproduction (0), a live engine re-run, or any AGI/RSI/Level-E
  claim.

## Next

- Test whether **compounding** appears when the noise distribution itself is learnable (a second
  latent variable), rather than independent per task.
- Give a human baseline the same meta-step selection; if it ties, the mechanism is the step search.
- Port the meta-step into the KSR-95 engine and re-run its `HUMAN_DESIGNED_EXPERT` arm.
- External: the KSR-105 clean-room runner is the current Stage-3 package; KSR-108 needs its own.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results.
- `RESULTS.json` — every arm, hypothesis, per-seed and per-generation row.
- Re-run: `python3 experiments/ksr108/ksr108.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer.**
