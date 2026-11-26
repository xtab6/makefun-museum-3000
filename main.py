"""Museum of the Year 3000 — make.fun entry.

Writes a single museum label, one line of at most 200 characters, to
/output/entry.txt: the label a museum in the year 3000 places next to an
ordinary object from today. The object is the group chat, misread by future
curators as a solemn gathering hall where dozens of humans assembled daily
to speak at once, read nothing, and leave feeling ignored together.

Deterministic: the same bytes on every run, no input, no network, no
dependencies. Only the output folder is written; the folder itself is never
removed, so the grader's mounted /output survives.
"""

import os
import sys

LABEL = (
    "Group Chat, c. 2024. Forty-seven humans gathered here daily to speak "
    "at once, read nothing, and leave feeling ignored \u2014 together."
)


def main() -> int:
    text = LABEL
    if not (1 <= len(text) <= 200):
        raise ValueError("label must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("label must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise ValueError("read-back mismatch in %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
