# KSR-112 / CAIN-43 — PERIOD-DETECT: 4-cycles, switches, and the growing-period boundary

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**External reproductions:** `0` · **Sealed:** no · **Run:** 24 fresh seeds (11201–11224), 12 generations, one frozen execution, exit 0.

## Verdict: `PARTIAL` — the detector generalizes to a 4-cycle and recovers from a switch, but is slow and fails on a growing period

The period is no longer hardcoded. G5 chooses the lag `p ∈ 1..4` whose repeated history best matches the
recent history. That works — but it needs `2p` history entries, so a lag-4 cycle is only detectable at
generation 8.

| Test | Diff | 95% CI | Holm p | Decision |
|---|---:|---|---:|---|
| H1 G5 vs G4 on cycle4 | +0.0417 | [0.033, 0.050] | 6.7e-09 | **NOT SUPPORTED** (below SESOI 0.05) |
| **H2 G5 vs G4 post-switch** | **+0.0833** | **[0.066, 0.101]** | **6.7e-09** | **CONFIRMED** |
| H3 G5 vs G4 growing | +0.0163 | [0.008, 0.024] | 8.0e-04 | **NOT SUPPORTED** (below SESOI) |
| **H4 cycle4 compounding (late−early)** | **+0.1250** | **[0.094, 0.156]** | **6.7e-08** | **CONFIRMED** |
| H5 G5 vs base oracle on cycle4 | −0.0660 | [−0.080, −0.052] | 6.7e-09 | **INFERIOR** (cold start) |
| H6 random control, G5 vs G4 | −0.0043 | [−0.009, 0.000] | 0.067 | tie |

## The curves

- **cycle4, G5:** `0,0,0,0,0,0,0,0, 0.130, 0.120, 0.135, 0.115` — the rise begins exactly at
  generation 8, when lag-4 becomes detectable. H4 confirms the rise; H1/H5 record the cost of the
  eight cold generations.
- **switch, G5:** `0,0,0,0, 0.104, 0.089, 0, 0, 0.130, 0.120, 0.135, 0.115` — it learns the 2-cycle
  at generation 4, resets at the switch (generations 6–7), then re-converges at generation 8. H2
  confirms the post-switch recovery.
- **growing, G5:** mostly zero, with isolated hits (`0.026` at gen 7, `0.104` at gen 9). The period
  changes faster than the history detector can confirm it. H3 does not reach SESOI.
- **random, G5:** ~0. The gain is schedule learnability, not a generic advantage.

## What this establishes

- **Supported:** a learned lag generalizes to a 4-cycle (compounding +0.125) and **recovers from a
  mid-run 2→4 switch** (+0.083 post-switch).
- **Not supported:** an overall 4-cycle advantage at SESOI (the cold start costs it), reaching the
  base oracle within 12 generations, and a growing-period schedule.
- **The boundary is structural:** a history-based lag detector needs `2p` confirmed entries and a
  period that is stable long enough to confirm. A period that grows every 3–4 generations defeats it.

## What the next design needs

- A **change-point detector** or a Bayesian prior over periods, so a switch is caught in 1–2
  generations instead of 2–4.
- A **hierarchical period model** that can increase the period (2→3→4) without relearning from zero.
- The base oracle remains the deployable ceiling; the task oracle is not a fair comparison.

## Limitations

- Constructed microcosm; affine right regime; symmetric integer noise.
- The history is the mean of 8 noisy observations; short periods are harder to confirm.
- A learned period is convergence to a predictable schedule, not open-ended compounding.
- No external reviewer; 0 independent reproductions.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results.
- `RESULTS.json` — every arm, hypothesis, per-generation curve.
- Re-run: `python3 experiments/ksr112/ksr112.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer.**
