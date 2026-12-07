#!/usr/bin/env python3
"""Watch signed snapshots and regenerate the evidence briefs when a new seal lands.

Default: detect a change and regenerate (no network, no git).
Add --publish to commit and push the public papers repo after regenerating.
HTML export for the Hugging Face Space is a separate step (it renders Markdown).

    python3 scripts/watch_new_seals.py --once \
        --snapshots /path/to/clawx-site --repo .

    python3 scripts/watch_new_seals.py --interval 900 --publish \
        --snapshots /path/to/clawx-site --repo .
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path


def fingerprint(snap: Path) -> str:
    rows = []
    for f in sorted(snap.glob("*-snapshot.json")):
        st = f.stat()
        rows.append(f"{f.name}:{st.st_mtime_ns}:{st.st_size}")
    return hashlib.sha256("\n".join(rows).encode()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshots", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--state", default=".brief_state.json")
    ap.add_argument("--interval", type=int, default=900)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--publish", action="store_true")
    a = ap.parse_args()

    snap = Path(a.snapshots)
    repo = Path(a.repo)
    state = repo / a.state
    gen = Path(__file__).with_name("generate_evidence_briefs.py")

    while True:
        fp = fingerprint(snap)
        prev = None
        if state.exists():
            try:
                prev = json.loads(state.read_text()).get("fingerprint")
            except Exception:
                prev = None
        if fp != prev:
            print(f"[watch] change detected ({str(prev)[:12]} -> {fp[:12]})", flush=True)
            subprocess.run([sys.executable, str(gen), "--snapshots", str(snap),
                            "--out", str(repo), "--all-useful"], check=False)
            state.write_text(json.dumps({"fingerprint": fp, "updated": time.time()}, indent=1))
            if a.publish:
                subprocess.run(["git", "-C", str(repo), "add", "-A"], check=False)
                subprocess.run(["git", "-C", str(repo), "-c", "user.name=CAIN Root Authority",
                                "-c", "user.email=security@cainstudio.online", "commit",
                                "-q", "-m", "Auto-publish new evidence briefs"], check=False)
                subprocess.run(["git", "-C", str(repo), "push"], check=False)
                print("[watch] published", flush=True)
        else:
            print("[watch] no change", flush=True)
        if a.once:
            return 0
        time.sleep(a.interval)


if __name__ == "__main__":
    raise SystemExit(main())
