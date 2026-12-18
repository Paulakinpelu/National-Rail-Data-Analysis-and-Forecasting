"""Smoke tests for repository integrity."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "National-Rail-Data-Analysis-and-Forecasting.ipynb"


def test_notebook_is_valid_json_with_cells() -> None:
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    assert notebook["cells"]


def test_docs_and_requirements_exist() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "requirements.txt").is_file()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "APA 7th" in readme
    assert "31,653" in readme
