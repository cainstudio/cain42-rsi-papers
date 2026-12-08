# KSR-104 / CAIN-43 — FAIR-VAL + AMBIGUITY: the validation win collapses; the learned-prior win survives

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`
**External reproductions:** `0` · **Sealed:** no · **Run:** 24 fresh seeds (10401–10424), one frozen execution, exit 0.
**Prereg sha256:** `d18e4c31355c27edcb797e61f96c8ace3271ffee5d3f31464ae21e822ec03125`

## Verdict

**Two different claims, separated.**

1. **Part A — the KSR-103 win was mostly information asymmetry.** Give the human the same
   validation set and the gap collapses from **+0.996** to **+0.067**: engine **0.9958**, human
   with validation **0.9292**. The engine retains a small edge, but the dramatic win does not
   survive a fair baseline.
2. **Part B — a real learned-prior advantage survives.** On a hidden-regime family where the
   right side is unobserved in train+validation, the engine learns the regime delta from
   development and scores **0.8625** against **0.0000** for fixed human rules (Holm
   3.2e-11). On the **random** version of the same family, both score **0.0000** — the ceiling.

## Part A — fair validation

| Arm | Query accuracy |
|---|---:|
| DIAG_VAL (engine) | **0.9958** |
| HUMAN_VAL (same validation, fit-all order) | **0.9292** |
| HUMAN_TRAIN / G2 / FROZEN | 0.0000 |
| ORACLE | 1.0000 |

- A1: +0.0667 (CI 0.037–0.096, Holm 2.2e-4) — non-inferior; the engine is slightly ahead.
- The KSR-103 result was **0.9958 vs 0.0000** because the human had no validation. With it, the
  human closes 93% of the gap. The honest reading: **validation access, not a search advantage,
  explains most of KSR-103.**

## Part B — ambiguous hidden regime

Train and validation are entirely on the left side of the breakpoint; the query is on the right.
The right affine is either **learnable** (`a2 = a1+1, b2 = b1+1`) or **random**.

| Arm | Learnable | Random |
|---|---:|---:|
| PRIOR (delta learned from 20 dev tasks) | **0.8625** | **0.0000** |
| HUMAN_CONT (right = left) | 0.0000 | 0.0000 |
| HUMAN_VAL (fit-all on train+validation) | 0.0000 | 0.0000 |
| ORACLE | 1.0000 | 1.0000 |

- B1: PRIOR vs HUMAN_CONT on learnable, **+0.8625** (CI 0.721–1.004, Holm 3.2e-11) — CONFIRMED.
- B2: PRIOR vs HUMAN_CONT on random, **0.0000** — non-inferior at the floor; **the ceiling**.
- B3: PRIOR vs HUMAN_VAL on learnable, **+0.8625** — CONFIRMED.

The engine learns a prior that the fixed human rules do not have. When the prior is learnable, that
is a genuine model-selection advantage. When it is random, the engine does not invent one: both
arms sit at zero.

## What the claim is now

- **Not** "the engine beats humans because it has validation." With the same validation, the
  advantage is +0.067, not +0.996.
- **Yes** "the engine can learn a hidden-regime prior from development and apply it to a held-out
  ambiguous family, beating fixed human rules by +0.86."
- **No** claim that it beats a human who is given the same prior-learning algorithm. The human
  baselines here are fixed algorithms. That comparison is the next test.

## Limitations

- Constructed microcosm; single breakpoint; affine regimes.
- The human baselines are fixed rules, not humans with the same development data and the same
  learning budget.
- The learned prior is a mean delta; it works because the learnable family is deterministic. A
  richer prior would need a model.
- No external reviewer; 0 independent reproductions.

## Next

1. Give the human baseline the **same prior-learning algorithm** and the same 20 dev tasks. If the
   engine still wins, the advantage is implementation/search; if it ties, the mechanism is the
   prior learning itself.
2. Test a **stochastic but learnable** prior (delta drawn from a small distribution), where a mean
   is insufficient and a conditional model is required.
3. External: KSR-97 R1–R3 verifier plus one unaffiliated reviewer; R4 stays `NOT OBTAINED`.

## Verification

- `MANIFEST.json` — sha256 of prereg, code, results.
- `RESULTS.json` — per-part, per-arm, per-seed rows.
- Re-run: `python3 experiments/ksr104/ksr104.py` (one frozen execution).

**Record integrity is not scientific truth. This is an unsealed, internally produced result with no
external reviewer.**
