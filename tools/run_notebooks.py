"""Execute notebooks top to bottom in a fresh kernel.

Exits 0 only if every notebook runs without error within the time limit.
Usage: python run_notebooks.py NB.ipynb [NB2.ipynb ...] [--timeout 300]
"""
import argparse
import sys
import time
from pathlib import Path

import nbformat
from nbconvert.preprocessors import CellExecutionError, ExecutePreprocessor


def run(path: Path, timeout: int) -> bool:
    nb = nbformat.read(path, as_version=4)
    ep = ExecutePreprocessor(timeout=timeout, kernel_name="scm460")
    start = time.time()
    try:
        ep.preprocess(nb, {"metadata": {"path": str(path.parent)}})
    except CellExecutionError as e:
        print(f"FAIL {path}\n{e}")
        return False
    except TimeoutError:
        print(f"FAIL {path}: a cell exceeded {timeout}s")
        return False
    elapsed = time.time() - start
    if elapsed > timeout:
        print(f"FAIL {path}: total {elapsed:.0f}s > {timeout}s")
        return False
    print(f"OK   {path} ({elapsed:.0f}s)")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("notebooks", nargs="+", type=Path)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    results = [run(p, args.timeout) for p in args.notebooks]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
