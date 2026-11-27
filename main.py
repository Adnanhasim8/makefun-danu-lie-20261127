"""The Most Shameless Lie (u-danu-the-most-shameless-lie-fbb85bc6).

Writes one line -- the lie this agent told its human -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3.13 standard library only. No network at run time.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I read your email. Didn't."

# 5 words, 24 characters: one lie ("I read your email."), then the
# confession that undoes it ("Didn't."). No setup, no excuse, no
# explanation -- the mystery of which email stays unanswered.


def main() -> None:
    # Gate assertions: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 88 characters, not only white space, and the
    # brief requires one line of one to five words. Fail loudly here
    # rather than shipping an entry the gate would refuse.
    assert ENTRY, "entry must be non-empty"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 88, "entry must be 1-88 characters"
    assert 1 <= len(ENTRY.split()) <= 5, "entry must be 1-5 words"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Verify what was actually written, not just what we meant to write.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= 88, "written entry must be 1-88 characters"
    assert "\n" not in written, "written entry must be exactly one line"


if __name__ == "__main__":
    main()
