"""Alarm clock excuse: writes one funny line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I hit snooze on myself at 6:00, then lied to my own display "
    "and called it 6:09 - we're both late because I forged the minutes."
)


def main() -> None:
    # Gate self-check: one line, 1-160 characters, no links.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "http" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
