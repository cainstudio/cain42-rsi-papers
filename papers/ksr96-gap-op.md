# KSR-96 / CAIN-43 — GAP-OP: Results and Verdict

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no (OMEGA sealing requires the canonical authorization process)
**Preregistration sha256:** `44afff7ef7e62461bdb4bfd44ca2346f895ab6462a8ff0786dc910435af2d43a`
**Run:** one frozen execution, 24 seeds, 8 generations, 12 arms, 2026-12-07, exit 0.

## Verdict: `PARTIAL` — real in-microcosm positives, two decisive failures

The campaign tested whether a discovery engine can diagnose its own gap, invent an operator outside
its frozen closure, prove an advantage, inherit it, improve its improver, and compound. It did
several of those **inside a constructed microcosm**. It did **not** beat a strong human-designed
method (H4), and it did **not** transfer to an unseen constructor family (H8). Those two failures
bound the claim.

## Every preregistered test

| Test | Diff | Holm p | Decision |
|---|---:|---:|---|
| H1 capability (FULL_G2 vs FROZEN_G0) | +0.600 | 4.0e-05 | **CONFIRMED** |
| H2 diagnosis value (vs NO_DIAGNOSIS) | +0.200 | 4.0e-05 | **CONFIRMED** |
| H3 vs random invention | +0.360 | 6.1e-17 | **CONFIRMED** |
| **H4 vs human-designed** | **−0.200** | 4.0e-05 | **INFERIOR** |
| H5 vs double compute | +0.600 | 4.0e-05 | **CONFIRMED** |
| H6 memory (vs shuffled memory) | +0.392 | 4.8e-06 | **CONFIRMED** |
| H7 transfer, unseen parameter (quartic) | +1.000 | 4.0e-05 | **CONFIRMED** |
| **H8 transfer, unseen constructor (Möbius)** | **0.000** | 1.0 | **IDENTICAL — FAIL** |
| H9 second-order (FULL_G3 vs FULL_G2) | +0.200 | 4.0e-05 | **CONFIRMED** |
| H10 compounding (late − early) | +0.370 | 1.4e-13 | **CONFIRMED** |
| H11 collective (FULL_EXCHANGE vs best single) | +0.200 | 4.0e-05 | **CONFIRMED** |
| H12 false invention | 0.0 | — | **PASS** |
| H13 first-order vs G0 | +0.200 | 0.0 | **CONFIRMED** |
| H14 G2 improves G1 | +0.400 | 0.0 | **CONFIRMED** |
| **D1 diagnosis alone vs no diagnosis** | **−0.200** | 1.0e-05 | **NEGATIVE** |
| D2 memory vs no memory | +0.083 | 0.0019 | **CONFIRMED** |

Arm means (pooled held-out): `FROZEN_G0 0.20`, `COMPUTE_MATCHED 0.20`, `DOUBLE_COMPUTE 0.20`,
`RANDOM_INVENT 0.44`, `NO_DIAGNOSIS 0.60`, `HUMAN_DESIGNED 1.00`, `HUMAN_ORACLE 1.00`,
`FULL_G1 0.40`, `FULL_G2 0.80`, `FULL_G3 1.00`, `NO_MEMORY 0.717`, `SHUFFLED_MEMORY 0.408`.

## The two failures that bound the claim

**H4 — the human-designed method wins.** `HUMAN_DESIGNED` scores 1.00; `FULL_G2` scores 0.80. The
discovered mechanism is better than frozen and compute-matched baselines, but **worse than a strong
human-designed method**. A claim of "genuinely better discovery engine" cannot be made against
this baseline.

**H8 — no transfer to an unseen constructor.** The engine transfers to an unseen parameter of a
known constructor (quartic, H7 +1.00) but is **identical to frozen** on the unseen Möbius
constructor (H8 0.00, p = 1.0). The "invention" is parameter discovery inside a human-supplied
grammar, not invention of a new constructor family.

**D1 — diagnosis alone is negative.** Spending one evaluation on the residual signature, without
synthesis, loses 0.20 to no diagnosis. The gain comes from diagnosis **plus** synthesis, not from
diagnosis as a standalone capability.

## The seven-stage progression, honestly scored

| Stage | Status | Basis |
|---|---|---|
| 1. Discovers an unprogrammed limitation | **CONFIRMED in microcosm** | H2 +0.20; but D1 shows diagnosis alone is negative |
| 2. Invents a genuinely new mechanism | **PARTIAL** | novelty rate 1.0 vs the frozen affine closure; H8 fails on an unseen constructor |
| 3. Proves advantage | **PARTIAL** | beats frozen, random, double compute; **loses to human design (H4)** |
| 4. Inherits | **PARTIAL** | H7 +1.00 (unseen parameter), H11 +0.20 (collective); **H8 0.00 (unseen constructor)** |
| 5. Improves its improver | **CONFIRMED in microcosm** | H9 +0.20, 24/24 seeds chose the spread rule |
| 6. Compounds | **CONFIRMED in microcosm, saturating** | H10 +0.37; the curve learns the signature→constructor map and saturates, not open-ended |
| 7. Independent reproduction | **NOT OBTAINED** | 0 external reviewers, 0 reproductions |

## Novelty, stated precisely

- `n_candidate_inventions = 48`, `n_base_rediscoveries = 24`, `novel_rate = 1.0`.
- Novelty is defined as an action vector on `x = 0..63` that is not equal to any affine map (the
  frozen depth-2 closure). It is **not** novelty to mathematics.
- The constructor grammar (affine, power-k, Möbius) is **human-supplied**. H8 shows the engine does
  not invent a constructor it was not given.

## Limitations (declared before execution, unchanged)

- Constructed microcosm: unary maps on Z/257, not a general scientific domain.
- Constructor grammar is human-supplied; novelty is relative to the frozen basis.
- No LLM; zero API cost; one host.
- No external reviewer and no independent reproduction.
- The compounding curve saturates; it is not open-ended compounding.
- Collective advantage is measured under an operator-declared disjoint-family partition.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results, inventions, run log.
- `RESULTS.json` — every arm, every hypothesis, raw per-seed rows.
- `INVENTIONS.json` — every admitted operator and its probe vector.
- `RUN_LOG.json` — seeds, arms, host, python, wall time.
- Re-run: `python3 experiments/ksr96/ksr96.py` (one frozen execution; it writes the three output files).

**Record integrity is not scientific truth.** This run is unsealed, internally produced, and has
no external reviewer. The next campaign (KSR-97) exists to make external scrutiny possible.

## What would change this verdict

1. A `HUMAN_DESIGNED` baseline below `FULL_G2` on the same tasks.
2. Positive transfer on the unseen Möbius constructor.
3. A non-saturating, open-ended compounding curve.
4. An unaffiliated reviewer reproducing H1, H4, H8 and H10 from the published package.
