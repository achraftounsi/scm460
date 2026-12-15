"""Check that every dataset listed in data/*/README.md loads with the expected row count.

Each data/<name>/README.md starts with front matter like:
---
files:
  - path: olist_orders_dataset.csv
    rows: 99441
---
Files are checked locally (data/<name>/<path>) and, with --remote, at the
course repo's raw GitHub URL.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
RAW = "https://raw.githubusercontent.com/achraftounsi/scm460/main/data"


def front_matter(readme: Path) -> list[dict]:
    text = readme.read_text()
    if not text.startswith("---"):
        return []
    block = text.split("---")[1]
    files, cur = [], None
    for line in block.splitlines():
        s = line.strip()
        if s.startswith("- path:"):
            cur = {"path": s.split(":", 1)[1].strip()}
            files.append(cur)
        elif s.startswith("rows:") and cur is not None:
            cur["rows"] = int(s.split(":", 1)[1])
    return files


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--remote", action="store_true")
    args = ap.parse_args()
    ok = True
    for readme in sorted(DATA.glob("*/README.md")):
        name = readme.parent.name
        for f in front_matter(readme):
            src = f"{RAW}/{name}/{f['path']}" if args.remote else readme.parent / f["path"]
            try:
                n = len(pd.read_csv(src, low_memory=False))
            except Exception as e:  # noqa: BLE001
                print(f"FAIL {name}/{f['path']}: {e}")
                ok = False
                continue
            if "rows" in f and n != f["rows"]:
                print(f"FAIL {name}/{f['path']}: {n} rows, expected {f['rows']}")
                ok = False
            else:
                print(f"OK   {name}/{f['path']} ({n} rows)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
