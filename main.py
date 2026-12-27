#!/usr/bin/env python3
"""Oatmeal Has a Lawyer — one polite rule for the office microwave.

The mechanism is corporate politeness wrapped around a threat:
fish is not banned, it simply has to leave with its owner,
because the next person's oatmeal has already retained legal
counsel. The rule sounds reasonable until the final clause
turns a shared kitchen smell into a pending lawsuit.
"""

from pathlib import Path

LINE = (
    "Kindly note, dear colleagues: fish is welcome here, but it must "
    "leave when you do — the next person's oatmeal has retained a lawyer."
)

CAP = 160
# Exact length guard: politeness first, legal threat last —
# the wording of both halves is load-bearing.
EXPECTED = 132


def main() -> None:
    """Write the single entry line to the grader output file."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE) == EXPECTED, f"line drifted: {len(LINE)} != {EXPECTED}"
    assert "\n" not in LINE, "entry must stay on one line"
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
