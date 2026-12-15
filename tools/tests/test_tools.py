import subprocess
import sys
from pathlib import Path

import nbformat

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

from make_student_version import make_student_version  # noqa: E402


def _nb(cells):
    nb = nbformat.v4.new_notebook()
    nb.cells = cells
    return nb


def test_strip_removes_solution_cells(tmp_path):
    sol = nbformat.v4.new_code_cell("x = 1")
    sol.metadata["tags"] = ["solution"]
    nb = _nb([nbformat.v4.new_markdown_cell("# Title"), sol, nbformat.v4.new_code_cell("assert True")])
    src, dst = tmp_path / "s.ipynb", tmp_path / "d.ipynb"
    nbformat.write(nb, src)

    stripped = make_student_version(src, dst)

    out = nbformat.read(dst, as_version=4)
    assert stripped == 1
    assert len(out.cells) == 2
    assert all("solution" not in c.metadata.get("tags", []) for c in out.cells)


def test_student_version_has_no_outputs(tmp_path):
    cell = nbformat.v4.new_code_cell("print(1)")
    cell.outputs = [nbformat.v4.new_output("stream", text="1\n")]
    cell.execution_count = 1
    src, dst = tmp_path / "s.ipynb", tmp_path / "d.ipynb"
    nbformat.write(_nb([cell]), src)

    make_student_version(src, dst)

    out = nbformat.read(dst, as_version=4)
    assert out.cells[0].outputs == []
    assert out.cells[0].execution_count is None


def _run(*paths):
    return subprocess.run([sys.executable, str(TOOLS / "run_notebooks.py"), *map(str, paths)],
                          capture_output=True, text=True)


def test_runner_passes_clean_notebook(tmp_path):
    p = tmp_path / "ok.ipynb"
    nbformat.write(_nb([nbformat.v4.new_code_cell("assert 1 + 1 == 2")]), p)
    assert _run(p).returncode == 0


def test_runner_fails_on_error_cell(tmp_path):
    p = tmp_path / "bad.ipynb"
    nbformat.write(_nb([nbformat.v4.new_code_cell("1/0")]), p)
    r = _run(p)
    assert r.returncode != 0
    assert "ZeroDivisionError" in r.stdout + r.stderr
