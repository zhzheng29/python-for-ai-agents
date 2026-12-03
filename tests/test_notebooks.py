"""Execute every notebook top to bottom and fail on any error.

Exercises are left unsolved in the notebooks, so they print ❌, but they never raise:
this test checks that every explanation and example cell runs cleanly.

Run with:  uv run pytest
"""
import shutil
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

NOTEBOOKS = sorted((Path(__file__).parent.parent / "notebooks").rglob("*.ipynb"))
NOTEBOOKS = [p for p in NOTEBOOKS if ".ipynb_checkpoints" not in p.parts]


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.stem)
def test_notebook_runs(path, tmp_path):
    # run a copy in a temp folder so files the notebook writes don't clutter the repo
    work = tmp_path / path.name
    shutil.copy(path, work)
    nb = nbformat.read(work, as_version=4)
    NotebookClient(nb, timeout=180, kernel_name="python3", resources={"metadata": {"path": str(tmp_path)}}).execute()


def test_found_all_notebooks():
    assert len(NOTEBOOKS) == 108
