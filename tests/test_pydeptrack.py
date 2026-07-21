from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from pydeptrack import scan  # noqa: E402


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_used_package_is_not_unused() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root / "alpha" / "__init__.py", "")
        _write(root / "alpha" / "core.py", "from beta import helper\nimport json\n")
        _write(root / "beta" / "__init__.py", "")
        _write(root / "beta" / "helper.py", "from alpha import core\nimport sys\n")
        _write(root / "gamma" / "__init__.py", "")
        _write(root / "unused_pkg" / "__init__.py", "")

        report = scan(root)
        # Public API should expose candidate_unused directly.
        assert hasattr(report, "candidate_unused")
        unused = report.candidate_unused
        assert "alpha" not in unused
        assert "beta" not in unused
        assert "unused_pkg" in unused
        assert "gamma" in unused


def test_deduplicate_top_level_names() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root / "pkg" / "__init__.py", "")
        _write(root / "pkg" / "a.py", "import requests\n")
        _write(root / "pkg" / "b.py", "import requests\n")

        report = scan(root)
        assert "requests" in report.import_names


def test_only_absolute_imports_count_as_used() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write(root / "alpha" / "__init__.py", "")
        _write(root / "alpha" / "core.py", "from . import helper\n")

        report = scan(root)
        assert "alpha" not in report.import_names
        unused = report.candidate_unused
        assert "alpha" in unused
