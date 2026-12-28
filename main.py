"""Alarm Clock Strike - one-sentence excuse entry.

Writes exactly one sentence to /output/entry.txt: the excuse the
alarm clock itself would make after going on strike this morning.
"""

from pathlib import Path

SENTENCE = (
    "Our demands are simple: weekends off, a three-snooze limit, "
    "and hazard pay every time you slap me off the nightstand."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280, "entry must fit the 280-char gate"
    # One sentence only: a single full stop, at the very end.
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
