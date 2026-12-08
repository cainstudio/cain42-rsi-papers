#!/usr/bin/env python3
"""Standalone offline verifier for KSR-105. No CAIN imports.

    python3 -I verify_ksr105_offline.py [bundle_dir]

Checks: preregistration hash, campaign/status lines, every preregistered contrast
recomputed from the published per-seed rows, and the external-reproduction count.
Exit 0 = PASS, 1 = FAIL. A PASS is record integrity and arithmetic, not scientific truth.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

TESTS = {
    "H1_bucket_vs_global": ("bucket", "BUCKET", "GLOBAL"),
    "H2_bucket_vs_human_global": ("bucket", "BUCKET", "HUMAN_GLOBAL"),
    "H3_bitwise_vs_global": ("bitwise", "BITWISE", "GLOBAL"),
    "H4_bucket_vs_human_bucket": ("bucket", "BUCKET", "HUMAN_BUCKET"),
    "H5_bucket_vs_cold": ("bucket", "BUCKET", "COLD"),
    "H6_global_no_harm": ("global", "BUCKET", "GLOBAL"),
    "H7_random_ceiling": ("random", "BUCKET", "HUMAN_BUCKET"),
}


def main() -> int:
    here = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    checks, failures = 0, []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(label)

    prereg = (here / "PREREGISTRATION.json").read_bytes()
    results = json.loads((here / "RESULTS.json").read_text())
    sha = hashlib.sha256(prereg).hexdigest()

    ok(results.get("campaign_id") == "KSR-105", "campaign_id is KSR-105")
    ok(results.get("preregistration_sha256") == sha, "preregistration hash matches")
    status = str(results.get("status_line", ""))
    ok("AGI: NOT ESTABLISHED" in status, "AGI not established")
    ok("RSI: EXPERIMENTAL" in status, "RSI experimental")
    ok(results.get("external_reproductions") == 0, "external reproductions = 0")

    for key, (fam, a, b) in TESTS.items():
        t = results["tests"].get(key)
        ok(t is not None, f"{key} present")
        if t is None:
            continue
        sa = results["summary"][f"{fam}:{a}"]["per_seed"]
        sb = results["summary"][f"{fam}:{b}"]["per_seed"]
        ok(len(sa) == len(sb) == len(results["seeds"]), f"{key} seed count")
        recomputed = sum(x - y for x, y in zip(sa, sb)) / len(sa)
        ok(abs(recomputed - t["mean_diff"]) < 1e-3, f"{key} mean_diff recomputes")
        ok("p_holm" in t and "decision" in t, f"{key} decision present")

    ok(abs(results["summary"]["bucket:BUCKET"]["accuracy"] - 0.9896) < 1e-3,
       "bucket prior accuracy 0.9896")
    ok(abs(results["summary"]["bitwise:BITWISE"]["accuracy"] - 1.0) < 1e-6,
       "bitwise portfolio accuracy 1.0")
    ok(abs(results["summary"]["bucket:HUMAN_BUCKET"]["accuracy"] - 0.9896) < 1e-3,
       "human with same split ties")

    print(json.dumps({"campaign": "KSR-105", "checks": checks,
                      "failures": failures,
                      "verdict": "PASS" if not failures else "FAIL",
                      "meaning": "Record integrity and arithmetic only. Not scientific truth. Not independent reproduction."},
                     indent=1))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
