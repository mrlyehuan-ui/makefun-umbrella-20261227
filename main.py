#!/usr/bin/env python3
"""Umbrella first-person excuse entry for make.fun.

Blind-test winner after ten polish rounds: hinge failure, Nia's hidden
copper tickets, and the rain shearing the last spoke.
"""
import os

ENTRY = (
    "I collapsed at the hinge when rain soaked my frame, while Nia hid nine "
    "copper tickets beneath my strap for her union vote, and rain sheared "
    "my last spoke."
)
MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
