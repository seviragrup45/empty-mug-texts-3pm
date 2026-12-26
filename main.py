"""Generate the competition entry text file for 'What an Empty Coffee Cup Would Text You at 3 PM'."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY_TEXT = (
    "Empty since 11:40. You fished a gummy bear from my cold dregs, wiped it "
    "on your jeans, and ate it. Refill by 3:08 or I tell Janet in HR. I serve a raccoon."
)


def validate_entry(text: str) -> str:
    """Validate that the entry is non-whitespace UTF-8 text within 1..160 characters."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    length = len(text)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise ValueError(f"Entry length {length} outside allowed range {MIN_CHARS}..{MAX_CHARS}.")
    text.encode("utf-8")
    return text


def write_entry(output_path: Path, text: str) -> None:
    """Write validated entry text to output_path as UTF-8, creating parent directories."""
    validated = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(validated)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    output_path = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(output_path, ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
