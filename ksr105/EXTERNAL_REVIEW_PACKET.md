# KSR-105 — External review packet (Stage 7 precondition, not closure)

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTIONS: 0`

This packet exists so an unaffiliated researcher can check KSR-105 and, if it holds, sign a
`cain42.external-review.v1` attestation. **It is not a review and does not claim one.**

## What to run

1. Clone the public repository:

   ```bash
   git clone https://github.com/cainstudio/cain42-rsi-papers
   # KSR-105 artefacts are under papers/ksr105-* and the campaign directory in the
   # primary repository; the standalone bundle is experiments/ksr105/.
   ```

2. Run the offline verifier with no CAIN engine code:

   ```bash
   python3 -I verify_ksr105_offline.py .
   ```

   Expected: `verdict: PASS`, `failures: []`, with the campaign status line and
   `external reproductions = 0`.

3. Run one clean-room arm. The smallest meaningful check is the bucket family:

   - take the 24 seeds and the four bucket deltas from the preregistration;
   - re-implement `make_task` for the bucket family and `BUCKET` / `GLOBAL` prediction;
   - confirm the mean difference is +0.9896 within your own tolerance.

   Do **not** import `cain/ksr105` or any CAIN module. If you do, it is not a clean-room arm.

## What to sign

Fill `external-review.template.json`:

- name, affiliation, independence, conflict of interest;
- the hashes you ran and the verifier hash;
- the clean-room arm you ran and its observed value;
- `PASS` / `FAIL` / `NOT_ATTEMPTED` for the verifier and the arm;
- any deviation from the instructions;
- an Ed25519 signature over the completed JSON and your public key.

Publish the signed attestation in the public repository's discussion or as a gist. A signed
attestation is the only thing that changes `EXTERNAL REPRODUCTIONS` from `0`.

## What you get

- `PREREGISTRATION.json`, `RESULTS.json`, `MANIFEST.json`, `REPORT.md`;
- `verify_ksr105_offline.py` (stdlib only);
- the `cain42.external-review.v1` template;
- the KSR-95 reference package and verifier:
  https://github.com/cainstudio/cain42-ksr95

## What you do not get

- CAIN engine source, private signing keys, or a guarantee that the result generalises.
- A claim that this packet is independent. It is an invitation.

## Reference result

| Arm | Accuracy |
|---|---:|
| BUCKET prior (bucket family) | 0.9896 |
| HUMAN_BUCKET (same split) | 0.9896 |
| GLOBAL / HUMAN_GLOBAL / COLD | 0.0000 |
| BITWISE portfolio (bitwise family) | 1.0000 |
| ORACLE | 1.0000 |

The fair reading: the engine matches a human with the same bucket split; it beats a global human
rule because the model class differs. It does not exceed a human with the same model.
