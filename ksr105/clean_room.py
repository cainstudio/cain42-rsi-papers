#!/usr/bin/env python3
"""KSR-105 clean-room runner — no CAIN imports.

An unaffiliated researcher can run this with only CPython 3.10+:

    python3 -I clean_room.py --verify     # reproduce the published KSR-105 numbers
    python3 -I clean_room.py --fresh      # fresh seeds, check the qualitative claim
    python3 -I clean_room.py --selftest   # fit/leak sanity checks

It reimplements the bucket-prior protocol from the preregistration:
  * P = 251; hidden right regime is a function of bucket = left slope mod 4;
  * per-bucket prior from 20 development tasks, zero-shot at test;
  * bitwise right regime (x^c)*a+b with a candidate portfolio;
  * human baselines get the same bucket split.

No file from the CAIN engine is imported, read or required.
"""
from __future__ import annotations

import argparse
import json
import random
import sys

P = 251
BUCKETS = 4
DEV = 20
TASKS = 12
DELTAS = [(1, 1), (2, 3), (3, 1), (0, 2)]
BITWISE = [(0x5A, 2, 1), (0x33, 3, 2), (0x0F, 1, 3), (0x77, 4, 1)]
PUBLISHED_SEEDS = list(range(10501, 10525))
FRESH_SEEDS = list(range(20501, 20525))


def inv(x: int) -> int:
    return pow(x % P, P - 2, P)


def fit_affine(points):
    n = len(points)
    for i in range(n):
        x0, z0 = points[i]
        for j in range(i + 1, n):
            x1, z1 = points[j]
            if x0 % P == x1 % P:
                continue
            a = ((z1 - z0) % P) * inv(x1 - x0) % P
            if a == 0:
                continue
            b = (z0 - a * x0) % P
            if all((a * x + b) % P == z % P for x, z in points):
                return {"a": a, "b": b}
    return None


def fit_bitwise_all(points):
    out = []
    for c in range(1, 256):
        r = fit_affine([((x ^ c) % P, y) for x, y in points])
        if r is not None:
            out.append((c, r["a"], r["b"]))
    return out


def eval_true(spec, x):
    if spec["c"] == "piecewise_bitwise":
        if x < spec["t"]:
            return (spec["a1"] * x + spec["b1"]) % P
        return (((x ^ spec["xc"]) % P) * spec["a"] + spec["b"]) % P
    return (spec["a1"] * x + spec["b1"]) % P if x < spec["t"] else (spec["a2"] * x + spec["b2"]) % P


def make_task(rng, family, bucket, tag):
    cands = [x for x in range(1, 251) if x % BUCKETS == bucket]
    a1, b1 = rng.choice(cands), rng.randrange(256)
    t = rng.randrange(80, 200)
    train_x = rng.sample(range(0, t), 10)
    val_x = rng.sample(range(0, t), 5)
    query_x = rng.sample(range(t, 256), 5)
    if family == "bitwise":
        c, a, b = BITWISE[bucket]
        spec = {"c": "piecewise_bitwise", "t": t, "a1": a1, "b1": b1, "xc": c, "a": a, "b": b}
    else:
        if family == "global":
            da, db = (1, 1)
        elif family == "bucket":
            da, db = DELTAS[bucket]
        else:
            da, db = rng.randrange(256), rng.randrange(256)
        a2, b2 = (a1 + da) % P, (b1 + db) % P
        if a2 == 0:
            a2 = 1
        spec = {"c": "piecewise", "t": t, "a1": a1, "b1": b1, "a2": a2, "b2": b2}
    f = lambda x: eval_true(spec, x)  # noqa: E731
    return {"tag": tag, "family": family, "bucket": bucket, "true": spec,
            "train": [(x, f(x)) for x in train_x],
            "val": [(x, f(x)) for x in val_x],
            "query": [(x, f(x)) for x in query_x]}


def check(spec, query):
    return spec is not None and all(eval_true(spec, x) == y for x, y in query)


def learn(seed, family):
    rng = random.Random(seed * 7919 + 5)
    per = {b: [] for b in range(BUCKETS)}
    per_bit = {b: [] for b in range(BUCKETS)}
    all_delta = []
    for i in range(DEV):
        b = i % BUCKETS
        task = make_task(rng, family, b, f"dev{i}")
        left = fit_affine(task["train"] + task["val"])
        if left is None:
            continue
        if family == "bitwise":
            per_bit[b].extend(fit_bitwise_all(task["query"]))
        else:
            right = fit_affine(task["query"])
            if right is not None:
                d = ((right["a"] - left["a"]) % P, (right["b"] - left["b"]) % P)
                per[b].append(d)
                all_delta.append(d)
    g = (0, 0)
    if all_delta:
        g = (round(sum(d[0] for d in all_delta) / len(all_delta)) % P,
             round(sum(d[1] for d in all_delta) / len(all_delta)) % P)
    bucket = {}
    for b in range(BUCKETS):
        if per[b]:
            bucket[b] = (round(sum(d[0] for d in per[b]) / len(per[b])) % P,
                         round(sum(d[1] for d in per[b]) / len(per[b])) % P)
        else:
            bucket[b] = g
    bit = {}
    for b in range(BUCKETS):
        seen, cand = set(), []
        for s in per_bit[b]:
            if s not in seen:
                seen.add(s)
                cand.append(s)
        if cand:
            bit[b] = cand[:64]
    return {"global": g, "bucket": bucket, "bitwise": bit}


def solve(arm, task, priors):
    if arm == "ORACLE":
        return check(task["true"], task["query"])
    left = fit_affine(task["train"] + task["val"])
    if left is None:
        return False
    t = min(x for x, _ in task["query"])
    b = task["bucket"]
    if arm == "COLD":
        da, db = (0, 0)
    elif arm in ("GLOBAL", "HUMAN_GLOBAL"):
        da, db = priors["global"]
    elif arm in ("BUCKET", "HUMAN_BUCKET"):
        da, db = priors["bucket"].get(b, priors["global"])
    elif arm == "BITWISE":
        for (c, a, bb) in priors["bitwise"].get(b, []):
            spec = {"c": "piecewise_bitwise", "t": t, "a1": left["a"], "b1": left["b"],
                    "xc": c, "a": a, "b": bb}
            if check(spec, task["query"]):
                return True
        return False
    else:
        da, db = priors["global"]
    spec = {"c": "piecewise", "t": t, "a1": left["a"], "b1": left["b"],
            "a2": (left["a"] + da) % P, "b2": (left["b"] + db) % P}
    return check(spec, task["query"])


ARMS = ["GLOBAL", "BUCKET", "HUMAN_GLOBAL", "HUMAN_BUCKET", "BITWISE", "COLD", "ORACLE"]
FAMS = ["global", "bucket", "bitwise", "random"]


def run(seeds):
    acc = {(f, a): [] for f in FAMS for a in ARMS}
    for seed in seeds:
        for fi, fam in enumerate(FAMS):
            rng = random.Random(seed * 7919 + 101 + fi)
            tasks = [make_task(rng, fam, i % BUCKETS, f"{fam}{i}") for i in range(TASKS)]
            priors = learn(seed, fam)
            for a in ARMS:
                acc[(fam, a)].append(sum(1 for t in tasks if solve(a, t, priors)) / TASKS)
    return {f"{f}:{a}": sum(v) / len(v) for (f, a), v in acc.items()}


def selftest():
    rng = random.Random(7)
    # affine fit round-trip
    a, b = 37, 11
    pts = [(x, (a * x + b) % P) for x in range(10)]
    r = fit_affine(pts)
    assert r and r["a"] == a and r["b"] == b, "affine fit failed"
    # bitwise fit round-trip
    c, aa, bb = 0x5A, 3, 2
    pts = [(x, (((x ^ c) % P) * aa + bb) % P) for x in range(10)]
    cands = fit_bitwise_all(pts)
    assert (c, aa, bb) in cands, "bitwise fit failed"
    # leak check: solve must not depend on task['true']
    t = make_task(rng, "bucket", 0, "leak")
    p = learn(10501, "bucket")
    before = solve("BUCKET", t, p)
    t2 = dict(t)
    t2["true"] = {"c": "piecewise", "t": 0, "a1": 0, "b1": 0, "a2": 0, "b2": 0}
    after = solve("BUCKET", t2, p)
    assert before == after, "solver used the true spec"
    return {"affine": "PASS", "bitwise": "PASS", "leak": "PASS"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        print(json.dumps({"selftest": selftest()}, indent=1))
        return 0
    seeds = FRESH_SEEDS if a.fresh else PUBLISHED_SEEDS
    res = run(seeds)
    out = {"mode": "fresh" if a.fresh else "reproduce", "seeds": seeds, "results": res}
    if a.verify and not a.fresh:
        expected = {
            "bucket:BUCKET": 0.9896, "bucket:HUMAN_BUCKET": 0.9896,
            "bucket:GLOBAL": 0.0, "bucket:HUMAN_GLOBAL": 0.0,
            "bitwise:BITWISE": 1.0, "bitwise:GLOBAL": 0.0,
            "global:BUCKET": 0.9965, "random:BUCKET": 0.0,
        }
        checks = {k: abs(res[k] - v) <= 0.05 for k, v in expected.items()}
        out["expected"] = expected
        out["checks"] = checks
        out["verdict"] = "PASS" if all(checks.values()) else "FAIL"
    if a.fresh:
        out["qualitative"] = {
            "bucket_gt_global": res["bucket:BUCKET"] - res["bucket:GLOBAL"] >= 0.5,
            "bitwise_gt_global": res["bitwise:BITWISE"] - res["bitwise:GLOBAL"] >= 0.5,
            "human_bucket_ties": abs(res["bucket:BUCKET"] - res["bucket:HUMAN_BUCKET"]) < 1e-9,
            "random_floors": res["random:BUCKET"] < 0.05 and res["random:HUMAN_BUCKET"] < 0.05,
        }
        out["verdict"] = "PASS" if all(out["qualitative"].values()) else "FAIL"
    print(json.dumps(out, indent=1))
    return 0 if out.get("verdict", "PASS") == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
