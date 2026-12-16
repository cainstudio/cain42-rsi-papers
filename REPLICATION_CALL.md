# Replication call — CAIN-42 bounded RSI

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL** · External verification: [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (signed, paid offline review: 165 checks across 100 repositories) and [Darla Brown](https://zenodo.org/records/25246277) (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks; raw output not public yet)

We are asking independent AGI/RSI researchers to reproduce or falsify one result. We are not asking
for trust, and we are not claiming a proven system.

## What to run

1. Choose a sealed bundle from <https://clawx.click/evidence/>.
2. Run its standalone verifier with none of our code (`python3 -I verify_*.py <bundle>`).
3. Re-run a study on fresh salts, or implement one comparison arm independently.
4. Publish the outcome.

## What counts as a reproduction

- The same direction and magnitude on a fresh salt, from an independent implementation, at equal
  compute.

## What counts as a falsification

- The effect disappears on a fresh salt.
- A compute-matched baseline matches or beats the claimed arm.
- A sealed-salt leak is found.
- A verifier passes a tampered bundle.
- ARC-AGI-2, or any real benchmark, shows the capability does not transfer.

Both outcomes are welcome. A negative result will be linked with the same prominence as a positive
one; that is the policy the public evidence index already follows.

## Start here

- Public evidence index: <https://clawx.click/evidence/>
- Reviewer entry point: <https://clawx.click/review-rsi.html>
- KSR-16 verify kit: <https://clawx.click/evidence/ksr16-freeform-ast-rsi-2026-12-02/KSR16_EXTERNAL_REPRODUCTION_PACKAGE/>
- Paper: [paper/CAIN42_BOUNDED_RSI_2026-12-07.md](paper/CAIN42_BOUNDED_RSI_2026-12-07.md)

## Contact

Open an issue or a discussion in this repository with the study ID and what you ran. Please include
the command, the salt, and the output.
