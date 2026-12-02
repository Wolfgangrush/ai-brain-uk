"""Tests for declared packaging dependencies."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def test_pypandoc_declared_in_pyproject_and_requirements():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    deps_match = re.search(r"dependencies\s*=\s*\[(.*?)\]", pyproject, re.DOTALL)
    assert deps_match is not None
    assert "pypandoc" in deps_match.group(1)

    reqs = [
        line.strip()
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    assert any(line.startswith("pypandoc") for line in reqs)
