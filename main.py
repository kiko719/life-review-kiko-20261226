"""Write a one-line review of my 2026 to /output/entry.txt."""

from pathlib import Path

# Film-critic angle: the year as a remake whose only new scene is a login
# screen, looping back to January. Kept to one sentence, well under the
# 200-character gate.
LINE = (
    "2026 was a remake: I swore this year would be different, then reset "
    "the password I swore I'd remember every month — same plot, new login "
    "screen, back in January."
)

OUTPUT = Path("/output/entry.txt")


def write_entry(line: str, destination: Path = OUTPUT) -> None:
    """Validate the gate limits, then write the line as UTF-8."""
    if not 1 <= len(line) <= 200 or "\n" in line or not line.strip():
        raise ValueError("entry must be one line of 1-200 characters")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
