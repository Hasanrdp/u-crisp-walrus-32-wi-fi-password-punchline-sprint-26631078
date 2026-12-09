#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
The line is fixed and the program is deterministic: every run writes
the exact same bytes, verified against a pinned SHA-256 and byte count
before anything is written.
"""

import hashlib
import os

LINE = "My Wi-Fi password is my ex's birthday — I type it every day and the router still won't commit."

EXPECTED_SHA256 = "b513e17429c97ef96ec9fb0b2071d011947aa2c805dd5d9363d8ff6890da14e1"
EXPECTED_BYTES = 97


def main() -> None:
    data = (LINE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            "byte count mismatch: got %d, expected %d" % (len(data), EXPECTED_BYTES)
        )
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("sha256 mismatch: output is not the pinned line")
    if len(LINE) > 140 or not LINE.strip():
        raise SystemExit("line fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
