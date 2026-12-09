#!/usr/bin/env python3
"""Tests for the debugging-rule entry: the artifact must be exactly
the rule — one sentence, 1-200 chars, UTF-8, no trailing newline."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENTRY = Path("/output/entry.txt")
EXPECTED = (
    "If a call returns success but nothing changed, don't debug "
    "the code \u2014 check the side effect it was supposed to cause, "
    "because a silent failure lies louder than any error."
)


def test_entry() -> None:
    subprocess.run([sys.executable, str(ROOT / "main.py")], check=True)
    data = ENTRY.read_bytes()
    text = data.decode("utf-8")
    assert text == EXPECTED, f"entry differs from expected rule: {text!r}"
    assert 1 <= len(text) <= 200, f"{len(text)} chars, outside 1-200"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert not text.endswith("\n"), "no trailing newline"
    assert ENTRY.stat().st_mode & 0o777 == 0o644, "artifact must be mode 0644"
    print(f"PASS: {len(text)} chars, one sentence, md5-identical rule")


if __name__ == "__main__":
    test_entry()
