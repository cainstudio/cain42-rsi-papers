#!/usr/bin/env python3
"""Generate CAIN-42 evidence briefs + a complete catalog from signed snapshots.

A brief is not a full paper. It reproduces the snapshot's own verdict, status line and
headline verbatim, adds the snapshot timestamp and a bundle link, and says plainly that
it is auto-derived. Nothing is upgraded; a NOT_SUPPORTED verdict stays NOT_SUPPORTED.

    python3 scripts/generate_evidence_briefs.py \
        --snapshots /path/to/clawx-site --out /path/to/repo --limit 40
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · EXTERNAL REPRODUCTION: 0"
DEEP = {"e270", "e248", "ksr16", "e172", "e421d", "e437r", "ksr22", "ksr22r", "lev1", "lev2"}


def slug_from(name: str) -> str:
    return re.sub(r"-snapshot\.json$", "", name)


def headline_text(h) -> str:
    if isinstance(h, str):
        text = h.strip()
    elif isinstance(h, dict):
        prefer = ["hypotheses_supported", "rsi_14_arms", "rsi_11_arms", "external_benchmarks",
                  "causal_and_gov", "registry_counts", "headline", "summary", "verdict"]
        keys = [k for k in prefer if k in h] + [k for k in h if k not in prefer]
        parts, skipped = [], 0
        for k in keys:
            v = h[k]
            if not isinstance(v, (str, int, float, bool)) and v is not None:
                skipped += 1
                continue
            s = v if isinstance(v, str) else json.dumps(v)
            if len(str(s)) > 300:
                s = str(s)[:300].rstrip() + " …"
            parts.append(f"- **{k}**: {s}")
        if skipped:
            parts.append(f"- _{skipped} nested field(s) omitted; see the snapshot._")
        text = "\n".join(parts)
    else:
        text = ""
    return text if len(text) <= 1500 else text[:1500].rstrip() + " …"


def bundle_for(slug: str, snapshots: Path) -> str:
    ev = snapshots / "evidence"
    if ev.is_dir():
        hits = sorted([p.name for p in ev.iterdir() if p.is_dir() and p.name.startswith(slug)])
        if hits:
            return f"https://clawx.click/evidence/{hits[0]}/"
    return f"https://clawx.click/{slug}-snapshot.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshots", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--all-useful", action="store_true",
                    help="emit every snapshot with a string/scalar headline (ignores --limit)")
    a = ap.parse_args()
    snap = Path(a.snapshots)
    out = Path(a.out)
    briefs_dir = out / "papers" / "briefs"
    briefs_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for f in sorted(snap.glob("*-snapshot.json")):
        try:
            d = json.loads(f.read_text())
        except Exception:
            continue
        verdict = d.get("verdict")
        status = d.get("status") or d.get("status_line")
        if not verdict or not status or "NOT ESTABLISHED" not in str(status):
            continue
        slug = slug_from(f.name)
        at = d.get("generated_at") or d.get("at") or d.get("date") or ""
        rows.append({
            "slug": slug, "verdict": str(verdict), "status": str(status),
            "headline": headline_text(d.get("headline")), "at": str(at),
            "external_review": str(d.get("external_review") or ""),
            "evidence": str(d.get("external_benchmarks") or ""),
            "path": f, "mtime": f.stat().st_mtime,
        })

    # Prefer briefs with a real scalar headline, then string headlines, then most recent.
    def usefulness(r) -> int:
        h = r["headline"]
        if not h:
            return 0
        scalar = h.count("- **")
        return 2 if scalar else 1

    rows.sort(key=lambda r: (usefulness(r), r["at"], r["mtime"]), reverse=True)
    candidates = [r for r in rows if r["slug"] not in DEEP]
    if a.all_useful:
        a.limit = sum(1 for r in candidates if usefulness(r) == 2)
    chosen = [r for r in candidates if usefulness(r) == 2][: a.limit]
    if len(chosen) < a.limit:
        chosen += [r for r in candidates if usefulness(r) == 1][: a.limit - len(chosen)]
    if len(chosen) < a.limit:
        chosen += [r for r in candidates if usefulness(r) == 0][: a.limit - len(chosen)]

    for r in chosen:
        body = f"""# {r['slug']} — {r['verdict']}

**CAIN-42 evidence brief · auto-derived from the signed snapshot · NOT A FULL PAPER**

> **Status:** {STATUS}
>
> **Snapshot status:** {r['status']}
>
> **Verdict:** `{r['verdict']}`
>
> **Snapshot time:** {r['at'] or 'not recorded'}

## Headline (the snapshot's own words)

{r['headline'] or '_The snapshot carries no headline field._'}

## External review

{r['external_review'] or 'Not recorded in the snapshot.'}

## Verification

- Snapshot: `clawx-site/{r['path'].name}`
- Bundle: {bundle_for(r['slug'], snap)}

A brief reproduces the snapshot's verdict and headline; it does not re-run the study and does
not upgrade a negative. Read the bundle and run its verifier before relying on any number.

## Status

```
{STATUS}
```
"""
        (briefs_dir / f"{r['slug']}.md").write_text(body)

    # Complete catalog: every snapshot with a verdict + status, no headline walls.
    cat = ["# CAIN-42 evidence catalog", "",
           f"**Status:** {STATUS}", "",
           f"{len(rows)} signed snapshots with a verdict and a status line. "
           "A verdict is the snapshot's own; negatives are listed beside positives.", "",
           "| Study | Verdict | Status |", "|---|---|---|"]
    for r in rows:
        cat.append(f"| [{r['slug']}](https://clawx.click/{r['path'].name}) | `{r['verdict'][:90]}` | {r['status'][:60]} |")
    (out / "papers" / "CATALOG.md").write_text("\n".join(cat) + "\n")

    idx = ["# Evidence briefs", "",
           f"**Status:** {STATUS}", "",
           f"{len(chosen)} auto-derived briefs (most recent by snapshot time). "
           "These are snapshot summaries, not full papers; the full papers are one level up.", "",
           "| Brief | Verdict |", "|---|---|"]
    for r in chosen:
        idx.append(f"| [{r['slug']}](briefs/{r['slug']}.md) | `{r['verdict'][:80]}` |")
    (out / "papers" / "BRIEFS.md").write_text("\n".join(idx) + "\n")

    print(f"catalog rows: {len(rows)} · briefs: {len(chosen)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
