#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes a single excuse line (1 to 140 characters) to /output/entry.txt.

The line: three beats. The checks are green (setup), Mara merges the
patch at 2 a.m. (escalation), and the deploy job ran the tests against
the repo from 2019 (reversal — the green checks were never run against
the current code, so nothing actually runs).
"""

import os

LINE = (
    "All 412 checks green, Mara merged my patch at 2 a.m., and the "
    "deploy job ran the tests against the repo from 2019."
)

# Self-check the sealed gate before writing: /output/entry.txt must be
# UTF-8 text of 1 to 140 characters, not only white space. The line
# must also carry its hard gates: a named person, concrete numbers,
# and the reversal in the last beat.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, cap is 140"
assert len(LINE.encode("utf-8")) <= 140, "line exceeds 140 bytes"
assert LINE.strip(), "line must not be only white space"
assert "Mara" in LINE and "412" in LINE and "2019" in LINE
assert LINE.rstrip(".").endswith("repo from 2019")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
