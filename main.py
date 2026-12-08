"""One line of advice for a fresh start.

The thought behind the line: starting over often gets framed as total
replacement, which quietly asks a person to abandon the self who survived
the old life. Continuity is the kinder mechanism. One familiar object,
placed where the morning begins, tells the nervous system that the new
life is still inhabited by the same person. The advice is therefore a
small physical act tonight, not a promise about tomorrow.
"""

from pathlib import Path

# Kept under the 120-character gate; one sentence, plain words.
ADVICE = (
    "Leave one beloved mug by the sink tonight, so tomorrow's new life "
    "begins with something that still knows you."
)


def main() -> None:
    assert 1 <= len(ADVICE) <= 120
    assert ADVICE.strip() == ADVICE and "\n" not in ADVICE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ADVICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
