# KSR-105 clean-room runner

**No CAIN imports. CPython 3.10+ only.** This is the independent-execution package for the
bucket-prior result. An outside researcher can run it without the engine, without the private keys,
and without trusting the CAIN evaluator.

## Run

```bash
python3 -I clean_room.py --selftest   # affine fit, bitwise fit, no-leak check
python3 -I clean_room.py --verify     # reproduce the published KSR-105 values
python3 -I clean_room.py --fresh      # fresh seeds 20501-20524, check the qualitative claim
```

Expected `--verify`:

```json
{"bucket:BUCKET": 0.9896, "bucket:HUMAN_BUCKET": 0.9896, "bucket:GLOBAL": 0.0,
 "bitwise:BITWISE": 1.0, "bitwise:GLOBAL": 0.0, "global:BUCKET": 0.9965,
 "random:BUCKET": 0.0, "verdict": "PASS"}
```

Expected `--fresh`: `bucket_gt_global`, `bitwise_gt_global`, `human_bucket_ties`,
`random_floors` all `true`.

## What it reimplements

- `P = 251`; the hidden right regime is a function of `bucket = left slope mod 4`.
- 20 development tasks; per-bucket mean delta; zero-shot at test.
- Bitwise right regime `(x^c)*a+b` with a candidate portfolio.
- The human baselines get the same bucket split.

## What it does not do

- It does not execute CAIN's live research engine.
- It does not reproduce KSR-95, KSR-96, KSR-100 or any sealed campaign.
- A PASS is record integrity and arithmetic, not scientific truth.
- The task generator is published, so this is not a hidden-benchmark evaluation.

## Attestation

If you run it, fill `external-review.template.json` (in the campaign directory) with what you ran,
your environment, the observed values, and an Ed25519 signature. Publish it. A signed attestation is
the only thing that changes the external count from 0.
