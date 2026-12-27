"""The Oatmeal Has a Lawyer.

Writes the single line to /output/entry.txt, exactly as the bounty
grader expects. Nothing else is written anywhere.

Ultra-polite sign voice, one clear rule (fish leaves with you), then the status flip: the next person's oatmeal has legal representation. Funny word lands last.
"""

import os

LINE = "Kindly note, dear colleagues: fish is welcome here, but it must leave when you do — the next person's oatmeal has retained a lawyer."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    for beat in ['Kindly note', 'fish is welcome', 'retained a lawyer']:
        assert beat in LINE, f"missing beat: {beat}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
