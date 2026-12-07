# KSR-98 / CAIN-43 — GAP-OP-FIX: Repair of the Two KSR-96 Failures

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**External reproductions:** `0` · **Sealed:** no · **Run:** one frozen execution, 24 fresh seeds, exit 0.
**Prereg sha256:** `4acb0a833612052933047cf40bfc8c96975c6f031f02e1a914337ab63bbebc5b`

## Verdict

**Both KSR-96 failures are repaired:**

- **H8 unseen-constructor transfer: `0.00` → `+1.00`** (24/24 seeds; CI [1,1]; p = 5e-6).
- **H4 vs human-designed: `−0.20` (INFERIOR) → `0.00`** (24/24 seeds tie; CI [0,0]) — inferiority is gone.

The repair also **saturates the substrate**: FULL_G2 reaches 1.00, so the memory, second-order,
compounding and collective tests now return `IDENTICAL` at ceiling. Those are no longer failures of
the mechanism; they are unmeasurable on this task until a harder substrate is introduced.

## What was wrong (diagnosed before the fix)

1. **Budget mismatch.** The KSR-96 preregistration specifies 4 evaluations per task (1 diagnosis +
   3 attempts). The code set `BUDGET = 3`, so diagnosis arms received only **2** attempts. The
   candidate list is `affine, p2, p3, p4, p5, p6, mobius`; `mobius` is index 6, so with 2 attempts
   it was never tested. That is why H8 was exactly 0.00.
2. **Fragile Möbius fit.** `fit_mobius()` returned `None` after the first triple whose solution did
   not verify all 10 points, instead of trying the remaining bounded triples. This could mark a
   genuine Möbius task as "unknown".
3. **Diagnosis discarded.** `signature()` computed `mobius_consistent` and `degree`, but
   `order_for()` passed only the coarse bucket to `learned_order()`. The `rational` bucket never
   appears in development, so its learned order was the default list and the diagnosis had no
   effect on what was tried.

## The repair (the only three changes)

1. `BUDGET = 4` — 1 diagnosis + 3 attempts, matching the frozen preregistration.
2. `fit_mobius()` tries up to 12 triples instead of returning after the first failed one.
3. `signature_order()` puts the constructor indicated by the residual signature first
   (`mobius` when `mobius_consistent`; `p<degree>` when a degree is identified), then the learned
   order. The hint is computed only from the 10 training pairs, never from `true_spec`.

## Results

| Test | KSR-96 | KSR-98 | Decision |
|---|---:|---:|---|
| H1 capability vs frozen | +0.60 | **+0.80** | CONFIRMED |
| H2 diagnosis value | +0.20 | +0.20 | CONFIRMED |
| H3 vs random invention | +0.36 | **+0.41** | CONFIRMED |
| **H4 vs human-designed** | **−0.20** | **0.00** | **no longer inferior** (tie, CI [0,0]) |
| H5 vs double compute | +0.60 | **+0.80** | CONFIRMED |
| H6 memory | +0.39 | 0.00 | IDENTICAL (ceiling) |
| H7 transfer, unseen parameter (p4) | +1.00 | +1.00 | CONFIRMED |
| **H8 transfer, unseen constructor (Möbius)** | **0.00** | **+1.00** | **CONFIRMED — FIXED** |
| H9 second-order | +0.20 | 0.00 | IDENTICAL (ceiling) |
| H10 compounding | +0.37 | 0.00 | IDENTICAL (ceiling) |
| H11 collective | +0.20 | 0.00 | IDENTICAL (ceiling) |
| D1 diagnosis alone | −0.20 | −0.20 | NEGATIVE |
| D2 memory vs no memory | +0.08 | 0.00 | IDENTICAL (ceiling) |
| H12 false invention | PASS | PASS | PASS |

Arm means (pooled held-out): `FROZEN_G0 0.20`, `COMPUTE_MATCHED 0.20`, `DOUBLE_COMPUTE 0.20`,
`RANDOM_INVENT 0.59`, `NO_DIAGNOSIS 0.80`, `HUMAN_DESIGNED 1.00`, `FULL_G1 0.60`,
`FULL_G2 1.00`, `FULL_G3 1.00`, `NO_MEMORY 1.00`, `SHUFFLED_MEMORY 1.00`.

## Honest interpretation

- **Fixed:** the engine now transfers zero-shot to an unseen constructor, and no longer loses to the
  human-designed method. This is the direct result of using the diagnosis it already computed.
- **Not shown:** compounding, second-order improvement, memory benefit or collective advantage in
  this run. FULL_G2 is at 1.00, so those contrasts are zero by ceiling, not by mechanism. Reporting
  them as "confirmed" would be wrong; they are `IDENTICAL`.
- **Still human-supplied:** Möbius is in the grammar. The engine selected it from the signature; it
  did not invent a new constructor family. H8 is transfer, not invention of new mathematics.
- **Still internal:** 0 external reviewers, 0 independent reproductions. The same team wrote the
  repair and the test.

## What the next experiment must do

The repair makes the current microcosm too easy. To test stages 5–6 (improve the improver,
compound), the next campaign needs a substrate where the correct constructor is **not** uniquely
identifiable from 10 points — for example a latent mixture of two constructors, a held-out family
whose signature is ambiguous, or a reduced training set. Without that, any compounding claim is
ceiling-limited and must not be made.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results, inventions, run log.
- `RESULTS.json` — every arm, every hypothesis, raw per-seed rows.
- `INVENTIONS.json` — every admitted operator and probe vector.
- Re-run: `python3 experiments/ksr98/ksr98.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced repair with no
external reviewer.**
