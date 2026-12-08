#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

One system prompt line (147 characters) targeting a real coding
agent failure mode: declaring work done without running the tests.
Writes the line to /output/entry.txt.

Python 3.13, standard library only. No network, no randomness,
no clock, no environment dependence: the output is a constant,
so two runs are byte-identical by construction.
"""

import os
import sys

ENTRY = "Run the tests covering your change before you say done, and quote their output verbatim \u2014 the failing lines themselves, never your summary of them."

GATE_MIN = 1
GATE_MAX = 200


def main() -> int:
    text = ENTRY
    # Gate self-check: UTF-8, 1-200 characters, not only whitespace,
    # a single sentence, no surrounding whitespace.
    assert isinstance(text, str)
    assert GATE_MIN <= len(text) <= GATE_MAX, f"length {len(text)} outside 1-200"
    assert text.strip() == text, "surrounding whitespace"
    assert text.count(".") == 1, "must be a single sentence"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back what was written and confirm it is exactly the gated
    # text: a partial or recoded write in the sandbox must fail loudly
    # here instead of silently reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the gated text"
    assert len(written.encode("utf-8")) == len(text.encode("utf-8"))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
