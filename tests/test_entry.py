import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from main import ENTRY

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_entry_matches_file():
    assert (ROOT / "entry.txt").read_text(encoding="utf-8") == ENTRY


def test_rules_gate():
    assert 1 <= len(ENTRY) <= 780
    assert ENTRY.strip()
    assert len(ENTRY.split()) <= 120


def test_shape():
    lines = ENTRY.strip().splitlines()
    assert len(lines) == 6
    for i, line in enumerate(lines[:5], start=1):
        assert line.startswith(f"{i}. ")
    assert lines[5].startswith("Why it works:")
    assert "http" not in ENTRY
