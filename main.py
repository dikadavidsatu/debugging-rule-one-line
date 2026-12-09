#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (a single sentence, at most 200
characters) to /output/entry.txt, the artifact the make.fun
judge compares two at a time on subject, trap, concreteness,
crispness and time saved.

The rule: when a call claims success but nothing changed,
the bug is a silent failure — so verify the side effect
before debugging the code that already "worked".
"""

from pathlib import Path
import sys

# ---------------------------------------------------------------------------
# The entry
# ---------------------------------------------------------------------------

# The rule — 170 characters, one sentence, no trailing newline
# in the artifact so the sealed gate measures exactly this text.
RULE = (
    "If a call returns success but nothing changed, don't debug "
    "the code \u2014 check the side effect it was supposed to cause, "
    "because a silent failure lies louder than any error."
)

# ---------------------------------------------------------------------------
# The gate (mirrors the sealed scorer: UTF-8, 1-200 chars, one sentence)
# ---------------------------------------------------------------------------

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the sealed gate's rules, else raise."""
    line = line.strip()
    if not line:
        raise ValueError("rule is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("rule must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"rule is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("rule must be exactly one sentence")
    return line


def main() -> None:
    line = validate(RULE)
    if "--check" in sys.argv:
        # Dry run: validate and report without writing the artifact.
        print(f"OK: {len(line)} chars, single sentence")
        print(line)
        return
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Make the artifact readable by the grader, whatever umask ran us.
    OUTPUT_PATH.chmod(0o644)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
