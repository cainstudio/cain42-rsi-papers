# Bounded Recursive Self-Improvement in Constructed Microcosms: Sealed Results, Published Negatives, and an Open Replication Call

**CAIN-42 / FIRME AI CORPORATION** · 2026-12-07 · DRAFT — NOT PEER REVIEWED

> **Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0
>
> This is not a claim of AGI. It is a report of bounded, sealed results and a request to falsify them.

## Abstract

We report a program of bounded recursive self-improvement (RSI) experiments in constructed
microcosms, run under pre-committed salts, disjoint development/calibration/sealed splits, and
compute-matched comparison arms. The strongest current result, E270, reaches 316/336 on sealed
tasks against 250 for the frozen predecessor (Holm-adjusted p = 3.8 × 10⁻¹⁹), and 36/36 against 4
on a non-invertible-operator domain. On external benchmarks it reaches 90.6% on CLadder v1 and
54/54 on a code-repair suite, while scoring 0/120 on ARC-AGI-2. External review has not been
obtained, and independent reproductions number zero. We publish the negative results alongside the
positive ones, including a direct failure of the selector-signal hypothesis (KSR-22R) and repeated
failures of second-order improvement (LEV-1, LEV-2, ROR-2/3). We also describe five governance
mechanisms that constrain self-modification, which are the subject of a deliberately small patent
program. We invite independent replication or falsification of every number below.

## 1. Scope and definitions

We use **recursive self-improvement** narrowly: a system that modifies its own search or evaluation
procedure and then produces a measurable gain on tasks it did not use to make the modification.
This is weaker than AGI and weaker than the "Level E" condition, in which an improved improvement
process produces better improvements in turn.

- **First-order RSI**: the library/mechanism improves and held-out performance rises.
- **Second-order RSI**: the *improver* improves, and the improved improver produces a larger gain
  than the original at equal budget.
- **Level E**: second-order improvement compounds across generations.

The program's own status is: first-order effects are measured in several constructed domains;
second-order effects are **not established**; Level E is **not established**; AGI is **not
established**.

## 2. Method

1. **Pre-committed salts.** Development, calibration and sealed salts are fixed before a run; the
   evolution never reads the sealed salts.
2. **Disjoint splits.** Mutation feedback and champion selection see only dev/cal; confirmation uses
   untouched sealed tasks and, in several studies, an unseen domain.
3. **Compute-matched arms.** Each study compares against a frozen champion, a 2×-budget control,
   random search, greedy scalar search, evolutionary search, beam search, a hand-designed policy,
   and ablations, at equal total evaluation budget.
4. **Sealed evidence.** Every number links to a signed bundle with an OMEGA seal and a standalone
   verifier that runs without CAIN code.
5. **Corrections published.** When a protocol error is found, the erratum and the superseded number
   are published (for example MTH-2, which removed an apparent methodology advantage at equal
   budget).

## 3. Results

| Study | Result | Status |
|---|---|---|
| E270 | 316/336 vs 250 frozen (Holm p = 3.795 × 10⁻¹⁹); non-invertible domain 36/36 vs 4 | Supported on sealed constructed domains |
| E248 | 140/228 vs 127 strongest frozen (Holm p = 0.0155) | Partial (6/8 hypotheses) |
| E262 / E258 / E254 | Mixed-arity depth-7/8, bidirectional MITM scheduling, multi-island consensus | Supported on constructed suites |
| E172 | Meta-level improvement +0.067 across 40 campaigns; +0.077 on fresh salts | Supported, bounded |
| CLadder v1 | 1305/1440 (90.6%) vs 923 observed (Holm p ≈ 3.5 × 10⁻⁹⁶) | External benchmark |
| Code repair | 54/54 | External benchmark |
| **ARC-AGI-2** | **0/120** | **Fails** |
| LEV-E1 | Repairing the evaluation/promotion rule improved subsequent improvements (12/12; clean copy 19/19) | One Level-E support |
| External review | `NOT_OBTAINED` | — |
| Independent reproductions | **0** | — |

## 4. Negative results we publish

- **KSR-22R — the selector-signal gate fails.** Validation score did not predict realized future
  gain once generation difficulty was controlled (partial r = −0.0686, bootstrap p = 0.630).
  Random admission achieved the highest held-out coverage. Verdict: negative for candidate-level
  validation on this substrate.
- **KSR-22 — no second-order RSI.** The modified improver lost to a compute-matched random search
  (−0.0507) and to 2× search (−0.0754).
- **LEV-1 — Level E not supported.** One meta-step gave +0.013 (p = 0.055, below the 0.03 bar); a
  second meta-step gave −0.003. The best arm was 3× search, not recursion.
- **LEV-2 — self-rewrite fails.** Asking the proposer to rewrite its own proposer made it worse
  (−0.0161) and worse than random configuration sampling (−0.0203).
- **ROR-2 / ROR-3 — no compounding, and protocol-sensitive.** A third-visit gain of −0.0033 (n.s.);
  the Level-E advantage appeared only under unpaired development.
- **MTH-2 — equal budget changes the answer.** An earlier methodology advantage had 75% more
  evaluations; at 700 vs 700 it did not replicate (p = 0.6875).

## 5. What this does not show

The domains are constructed microcosms. Transfer is near. The same team designed, ran and audited
every study. There is no external reviewer and no independent reproduction. The system fails
ARC-AGI-2 completely. None of this is evidence of general RSI, and none of it is evidence of AGI.
The correct reading is: **bounded, sealed, reproducible-on-our-substrate effects, with the failures
published.**

## 6. Governance mechanisms and the patent program

The RSI search algorithms are the least defensible part of this work: program synthesis, genetic
programming, archive search and macro mining have deep prior art (DreamCoder, FunSearch,
AlphaEvolve, AlphaTensor). The more defensible material is the **governance shell** around
self-modification. We are preparing provisional filings, none filed yet, on five families:

| Family | Mechanism | Why it is separate |
|---|---|---|
| PP-08 | Installation gate for self-generated modifications: evidence-bound, expiring, single-use promotion certificates | The runtime write barrier, not the statistics |
| PP-09 | Long-duration swarm missions: shared activity log, epoch-bound action tickets, commit-boundary kill switch | Mission-epoch coordination, not the memory fabric |
| PP-10 | Governed self-modification lifecycle: proposer ≠ approver, capability-trust conservation, staged promotion | The lifecycle and trust accounting, not the certificate |
| PP-11 | Long-horizon trajectory firewall: typed drift findings over an authority-neutral hash chain | The detector, not the authorization receipt |
| PP-12 | Behaviour-keyed recall of learned skills: anti-resurrection across merged stores, retraction and rebuild | Behaviour key + scope union + descendant rebuild |

**Why five and not "many".** The project's own 349-candidate inventory collapses into these
families; the rest are implementation variants or prior art. A patent on a benchmark result is not
available, a patent on "AGI" is not available, and a large portfolio of narrow variants is a cost,
not a moat. Five defensible families with specific claims are worth more than a hundred weak ones.

## 7. Replication

1. Pick a sealed bundle at <https://clawx.click/evidence/>.
2. Run its standalone verifier with none of our code.
3. Re-run a study on fresh salts, or implement one arm independently.
4. Publish the outcome, positive or negative.

Reviewer entry point: <https://clawx.click/review-rsi.html>. KSR-16 verify kit:
<https://clawx.click/evidence/ksr16-freeform-ast-rsi-2026-12-02/KSR16_EXTERNAL_REPRODUCTION_PACKAGE/>.

## 8. References and prior art

- Internal study IDs: E270, E248, E262, E258, E254, E172, KSR-22R, LEV-1, LEV-2, ROR-2, ROR-3,
  MTH-2. Each has a signed bundle in the public evidence index.
- ARC-AGI-2 (Chollet et al.) — the benchmark this system fails.
- CLadder (Wang et al.) — the external benchmark cited above.
- DreamCoder (Ellis et al.), FunSearch (Romera-Paredes et al.), AlphaEvolve (Novikov et al.),
  AlphaTensor (Fawzi et al.) — prior art in program search and synthesis.
- Darwin Gödel Machine (Zhang et al.) — prior art in empirically gated self-modification.

## Appendix — status lines

```
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED
EXTERNAL REPRODUCTION: PENDING (0 attestations) · EXTERNAL REVIEW: NOT OBTAINED
```

*Corrections and negative results are published with the same weight as positive ones. If a number
here cannot be reproduced from its bundle, that is the most important result in this paper.*
