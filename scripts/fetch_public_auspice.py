#!/usr/bin/env python3
"""Fallback for the clade assignment: download the PUBLIC Nextstrain Auspice JSON (it carries `clade_membership` for every tip)
when no locally built one (scripts/run_nextstrain_nipah.sh) exists, so a fresh install still gets clades without the Nextstrain env.

    fetch_public_auspice.py <url> <dest.json>

Exit 0 and does nothing if <dest> already exists (a local build always wins). A failed download leaves nothing behind and exits 1
(the caller keeps running without clades and does not retry for an hour). Records the source in <dest dir>/PROVENANCE.txt.
"""
import gzip
import json
import sys
import urllib.request
from datetime import date
from pathlib import Path


def main():
    url, dest = sys.argv[1], Path(sys.argv[2])
    if dest.exists():
        return 0
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip", "User-Agent": "primer-validation-pipeline"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    d = json.loads(raw.decode("utf-8"))
    if "tree" not in d:
        print("[error] %s is not an Auspice JSON" % url, file=sys.stderr)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".tmp")
    tmp.write_bytes(raw)
    tmp.replace(dest)
    prov = dest.parent / "PROVENANCE.txt"
    if not prov.exists():
        prov.write_text("clades: public Auspice JSON %s, downloaded %s (no local nextstrain build; run scripts/run_nextstrain_nipah.sh to build it locally)\n"
                        % (url, date.today().isoformat()), encoding="utf-8")
    print("[info] downloaded the public Auspice JSON (%s) for the clade assignment" % url, file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:                      # offline, blocked, bad JSON ...
        print("[warn] could not download the public Auspice JSON: %s" % exc, file=sys.stderr)
        sys.exit(1)
