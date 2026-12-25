"""The Funniest One-Line Excuse Your Toaster Gave for Burning Breakfast.

The toaster speaks in first person and refuses to take the blame: the
owner chose setting six, wandered off for a shower, and still expected
lightly toasted bread.  The closing comparison to a smoke alarm with
slots carries the punchline.  This script validates the line against
the bounty gate and writes it to ``entry.txt`` beside this file.
"""

from pathlib import Path

# The exact submission line.  Note the single quotes around the owner's
# optimistic description of the result.
TOASTER_EXCUSE = (
    "I burned it because you set me to 6, left for a shower, and "
    "called it 'lightly toasted' - I am a toaster, not a smoke alarm "
    "with slots."
)

# Bounty gate: one line, at most 160 characters.
CHARACTER_CAP = 160
EXPECTED_LINES = 1

# The accusation, the alibi and the punchline must all stay in place.
REQUIRED_PARTS = (
    "set me to 6",
    "left for a shower",
    "lightly toasted",
    "smoke alarm with slots",
)


def physical_lines(text: str) -> int:
    """Return the number of lines, or zero for empty text."""
    return text.count("\n") + 1 if text else 0


def verify_length(text: str) -> None:
    """Reject empty text and anything beyond the character cap."""
    if not text.strip():
        raise ValueError("excuse is empty")
    if len(text) > CHARACTER_CAP:
        raise ValueError(
            f"excuse is {len(text)} chars, cap is {CHARACTER_CAP}"
        )


def verify_shape(text: str) -> None:
    """The excuse must be one tidy line with no padding or gaps."""
    if physical_lines(text) != EXPECTED_LINES:
        raise ValueError("excuse must be exactly one line")
    if text != text.strip():
        raise ValueError("excuse has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("excuse contains a double space")


def verify_parts(text: str) -> None:
    """Check that the blame, the shower and the punchline remain."""
    missing = [part for part in REQUIRED_PARTS if part not in text]
    if missing:
        raise ValueError(f"excuse is missing parts: {missing}")


def gate_check(text: str) -> str:
    """Run all gate checks and hand the text back unchanged."""
    verify_length(text)
    verify_shape(text)
    verify_parts(text)
    return text


def destination() -> Path:
    """The entry file sits in the same directory as this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    excuse = gate_check(TOASTER_EXCUSE)
    target = destination()
    target.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)
    print(f"wrote {target} ({len(excuse)}/{CHARACTER_CAP} chars, 1 line)")


if __name__ == "__main__":
    main()
