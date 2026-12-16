# Independent reproduction package — KSR-81R

**Status:** published 2026-12-08 · invitation open · 1 signed external result ([Darla Brown](https://zenodo.org/records/25246277), 15 December 2026; run output not public yet).

Most CAIN papers publish sealed evidence and offline verifiers. That supports
record-level checking, not execution. The first target selected for genuine external
execution is KSR-81R because it is deterministic, needs no model weights or API keys,
and fits in 6–12 minutes on four CPU cores.

**https://github.com/cainstudio/cain-43-independent-reproduction**

The package contains the frozen engine, all 40 sealed raw seed files, a 14-claim
preregistration with effect floors and tolerances, an independent evaluator that
imports no CAIN scorer, an 11-case adversarial suite, and a researcher-signed
attestation workflow.

Internal packaging test: 14/14 primary claims, 0 deterministic-arm mismatches,
6 disclosed deviations in one hash-dependent secondary null control. **Not
independent, not counted.**

```
EXTERNAL REVIEWER ATTESTATIONS ........ 1  (scoped; independence unverified)
VERIFIED INDEPENDENT OFFLINE/STAT .... 0
SIGNED LIVE ENGINE REPRODUCTIONS ...... 1  (Darla Brown; run output not public yet)
INDEPENDENT SCIENTIFIC REPLICATIONS ... 0
```

A rerun of this engine is a live reproduction (Class D), not a new scientific
replication (Class E). Class E remains zero.
