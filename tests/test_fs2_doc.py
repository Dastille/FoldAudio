"""Guard: FS-2 numbers quoted in the docs must match the committed log."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "artifacts" / "folding-scout" / "fs2-2026-11-29.log"
DOCS = [
    ROOT / "docs" / "foldaudio-whitepaper.md",
    ROOT / "docs" / "folding-math-scout.md",
]


def _verdicts() -> dict[str, re.Match]:
    text = LOG.read_text(encoding="utf-8")
    pats = {
        "H1": r"H1 .*?: (\d+) cells; C/A min (\S+) median (\S+) max (\S+) .*-> (\w+)",
        "H2": r"H2 .*?: (\d+) cells; B/C min (\S+) .* median (\S+) max (\S+); below bar (\d+) -> (\w+)",
        "H3": r"H3 .*?: (\d+) cells; C/A min (\S+) median (\S+) max (\S+);.* -> (\w+)",
    }
    out = {}
    for k, p in pats.items():
        m = re.search(p, text)
        assert m, f"{k} verdict line missing from {LOG.name}"
        out[k] = m
    return out


def test_fs2_log_verdicts_are_the_reported_ones() -> None:
    v = _verdicts()
    assert v["H1"].group(5) == "HELD"
    assert v["H2"].group(6) == "FALSIFIED"
    assert v["H3"].group(5) == "HELD"
    assert "RUN INVALID" not in LOG.read_text(encoding="utf-8")


def test_fs2_doc_numbers_come_from_log() -> None:
    v = _verdicts()
    h1, h2, h3 = v["H1"], v["H2"], v["H3"]
    expected = [
        f"C/A {h1.group(2)}–{h1.group(4)}",
        f"B/C {h2.group(2)}–{h2.group(4)}",
        f"median {h2.group(3)}",
        f"{h2.group(5)} ",
        f"C/A {h3.group(2)}–{h3.group(4)}",
        f"median {h3.group(3)}",
    ]
    for doc in DOCS:
        text = doc.read_text(encoding="utf-8")
        missing = [e for e in expected if e not in text]
        assert not missing, (doc.name, missing)
