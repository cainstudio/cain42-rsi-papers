# KSR-103 / CAIN-43 — BOUNDARY-SHIFT: validation beats the fixed human map

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no · **Run:** 24 fresh seeds (10301–10324), one frozen execution, exit 0.
**Prereg sha256:** `e507c24217ca91ea728365bfb804610b0792673a78a436f11b24c2f4c6099577`

## Verdict

**The engine beats the fixed human map on a hidden-regime task: 0.9958 vs 0.0000** (Holm
p = 8.9e-40). It does so by using evidence the human map ignores — the validation set.

This is a **narrow, constructed** result, not general intelligence. The asymmetry is the
intervention: the engine is given validation; the human baseline is a fixed train-signature map and
never reads it.

## The task

Every task is a piecewise-linear function `y = a1x+b1 for x < t`, `y = a2x+b2 for x >= t`.

- All 10 **training** x are below `t`, so the training set fits affine.
- **Validation** contains 3 points below `t`, the breakpoint `t`, and 3 points above `t`.
- **Query** contains 2 points below and 3 at/above `t`.

The training signature says "affine". The human map, the train-only diagnosis and the flat learned
policy all choose affine; affine fits train but fails query. The engine's two-stage fit reads the
hidden regime from validation.

## Results

| Arm | Query accuracy |
|---|---:|
| **DIAG_VAL (two-stage train+validation)** | **0.9958** |
| ORACLE (true spec) | 1.0000 |
| HUMAN_DESIGNED (fixed train map) | 0.0000 |
| DIAG_TRAIN (fit-derived, train only) | 0.0000 |
| G2_FLAT | 0.0000 |
| FROZEN / RANDOM / 2× compute | 0.0000 |

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 vs human | +0.9958 | [0.987, 1.004] | 8.9e-40 | **CONFIRMED** |
| H2 vs train-only diagnosis | +0.9958 | [0.987, 1.004] | 8.9e-40 | **CONFIRMED** |
| H3 vs G2 | +0.9958 | [0.987, 1.004] | 8.9e-40 | **CONFIRMED** |
| H4 vs oracle | −0.0042 | [−0.013, 0.004] | 0.328 | non-inferior within 0.05 |
| H5 vs 2× compute | +0.9958 | [0.987, 1.004] | 8.9e-40 | **CONFIRMED** |
| H6 vs random | +0.9958 | [0.987, 1.004] | 8.9e-40 | **CONFIRMED** |

## Why the controls fail

- **Human map / DIAG_TRAIN / G2**: they fit on train. `fit_piecewise(train)` returns `None`
  because the right side of the breakpoint has no training points. Affine fits train perfectly and
  is chosen; it fails the query.
- **2× compute**: doubling the same train-only order does not add the validation information.
- **Random**: the correct piecewise spec cannot be fit from train alone, so a random order does not
  help.

## The mechanism

`fit_pw_2stage(train, val)`:

1. Fit affine on train (the visible regime).
2. For each validation x above the train range, fit affine on validation points at or above it.
3. Build the piecewise spec; accept only if it fits all train+validation.
4. Score on the query.

This is **model selection using an independent validation set**, not a new constructor. The
piecewise constructor already existed; the new capability is using validation to fit the hidden
regime.

## What this does and does not show

**Does:** the engine can recover a regime that is invisible in training when a validation set
exposes it, and this beats a fixed human map by +0.996 on this task.

**Does not:** show a new primitive, cross-lineage inheritance, second-order improvement or
compounding; the task is a single-breakpoint linear microcosm; the human map was not given the
validation set. A human with validation would also solve it. External reproductions remain **0**.

## Next

1. Give the human baseline the same validation set; if it still loses, the engine has an
   implementation or search advantage, not just an information asymmetry.
2. Test **ambiguous fits** where two constructors both fit train+validation and only the query
   separates them.
3. Test **inheritance**: does a second lineage receiving the two-stage mechanism solve the task
   without re-deriving it?
4. External: KSR-97 R1–R3 verifier plus one unaffiliated reviewer; R4 stays `NOT OBTAINED`.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results.
- `RESULTS.json` — every arm, every hypothesis, per-seed rows.
- Re-run: `python3 experiments/ksr103/ksr103.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer.**
