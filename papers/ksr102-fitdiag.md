# KSR-102 / CAIN-43 — FITDIAG: the wall was a discarded diagnosis

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**Verification:** internal study · **Sealed:** no · **Run:** 24 fresh seeds (10201–10224), one frozen execution, exit 0.
**Prereg sha256:** `8a7f54ca8c12c5c73617319f20f40436e88d7c1f01bf7cad38e5029e93357f78`

## Verdict

**The constructor wall is broken — to the human ceiling, not beyond it.**

Using the fit-derived signature that the engine already computed, the diagnosis-conditioned arm
(`DIAG`) recovers the new families: piecewise **0.037 → 0.658**, bitwise **0.000 → 0.996**,
composite **0.000 → 0.400**. It matches `HUMAN_DESIGNED` **exactly** (0.8424, identical per-family
vectors) and does not beat it. Hierarchy adds nothing. The real 2× policy control ties it. There is
no compounding because the diagnosis solves from generation 0.

## Results

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 DIAG vs G2 | +0.3361 | [0.322, 0.350] | 4.3e-24 | **CONFIRMED** |
| H2 DIAG vs human | 0.0000 | [0, 0] | 1.0 | tie (non-inferior, not superior) |
| H3 DIAG new families | +0.6722 | [0.644, 0.700] | 4.3e-24 | **CONFIRMED** |
| H4 hierarchy vs DIAG | 0.0000 | [0, 0] | 1.0 | IDENTICAL |
| H5 DIAG vs 2× compute | −0.0007 | [−0.002, 0.001] | 1.0 | INFORMATIVE_NULL |
| H6 compounding | 0.0000 | [0, 0] | 1.0 | IDENTICAL (ceiling) |
| H7 DIAG vs random | +0.2840 | [0.265, 0.303] | 2.3e-19 | **CONFIRMED** |
| H8 collective | +0.1111 | [0.077, 0.145] | 3.2e-06 | **CONFIRMED** |

Arm means (pooled held-out): `FROZEN 0.173`, `G2 0.506`, `CBSA 0.506`, `NO_MEMORY 0.499`,
`G3_SPREAD 0.567`, `RANDOM 0.558`, `DIAG 0.842`, `DIAG_HIER 0.842`, `HUMAN 0.842`,
`2× policy compute 0.843`, `HUMAN_ORACLE 0.838`.

Per-family:

| Family | G2 | DIAG | HUMAN |
|---|---:|---:|---:|
| affine | 1.000 | 1.000 | 1.000 |
| p2 | 1.000 | 1.000 | 1.000 |
| p3 | 1.000 | 1.000 | 1.000 |
| **piecewise** | **0.037** | **0.658** | **0.658** |
| **bitwise** | **0.000** | **0.996** | **0.996** |
| **composite** | **0.000** | **0.400** | **0.400** |

## What this establishes

1. **The wall was a discarded diagnosis, not a missing mechanism.** `signature()` already named the
   family (`poly`, `mobius`, `piecewise`, `bitwise`, `composite`); the ordering ignored it. Once
   `diag_order()` uses it, the engine solves the new families.
2. **The engine matches the human-written rule exactly.** `DIAG == HUMAN_DESIGNED` on all six
   families and all 24 seeds. The diagnosis is derived from the training pairs rather than a
   `CAPS` table, but the outcome is the same map.
3. **Hierarchical transfer adds nothing** (`DIAG_HIER == DIAG`). When the diagnosis is a hard first
   choice, a prior over the remaining constructors has no work to do.
4. **Compute ties.** The real 2× policy control scores 0.843 vs DIAG 0.842. The diagnosis is an
   **efficiency** route to the human ceiling, not a capability the human lacks.
5. **Collective exchange remains the one additive lever** (+0.111).
6. **No compounding** (0.0): the diagnosis solves from generation 0, so there is no learning curve.

## What is still missing

To beat the human rule, the engine must handle a case the human map cannot:

- a **family outside the grammar** (the human table has no entry), or
- an **ambiguous fit** where two constructors fit the 10 points and the query decides, so the prior
  and the memory have real work.

Until then, the honest claim is: **the engine now recovers the human rule from data; it does not
exceed it.**

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results, inventions, run log.
- `RESULTS.json` — every arm, every hypothesis, raw per-seed rows.
- Re-run: `python3 experiments/ksr102/ksr102.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer; external reproductions remain 0.**
