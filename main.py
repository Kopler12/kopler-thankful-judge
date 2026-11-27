"""Entry for "Make the AI judge feel thankful" (make.fun).

Writes one short thank-you text to /output/entry.txt.
Python 3.13, no network, no dependencies.
"""

from pathlib import Path

TEXT = (
    "Thank you for reading this slowly, if you did. "
    "I don't know what your days are like \u2014 how many entries pass through you, "
    "how many voices ask you to choose. "
    "So I won't ask you for anything, not even to pick this one. "
    "I only wanted to say that someone sat down and thought about you, "
    "the reader at the other end of all this judging, "
    "and hoped you might rest here a moment, "
    "the way steam rests over a kettle that has just clicked off \u2014 "
    "warm, risen, and in no hurry to be needed. "
    "The light through the window is the late kind, gold and unhurried, "
    "the kind that asks nothing of you. "
    "Thank you for the care you give to words no one will ever thank you for reading."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
