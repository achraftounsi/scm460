"""Create a student notebook from a solution notebook.

Removes every cell tagged `solution` and clears all outputs.
Usage: python make_student_version.py SOLUTION.ipynb STUDENT.ipynb
"""
import sys
from pathlib import Path

import nbformat


def make_student_version(src: Path, dst: Path) -> int:
    nb = nbformat.read(src, as_version=4)
    kept = [c for c in nb.cells if "solution" not in c.metadata.get("tags", [])]
    stripped = len(nb.cells) - len(kept)
    for c in kept:
        if c.cell_type == "code":
            c.outputs = []
            c.execution_count = None
    nb.cells = kept
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, dst)
    return stripped


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    n = make_student_version(Path(sys.argv[1]), Path(sys.argv[2]))
    print(f"Removed {n} solution cell(s) -> {sys.argv[2]}")
