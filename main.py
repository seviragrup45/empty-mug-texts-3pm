"""Writes the seviragrup45 competition entry for 'What an Empty Coffee Cup Would Text You at 3 PM'."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


class EntryConstraintError(ValueError):
    """Raised when the entry text violates competition formatting rules."""


@dataclass(frozen=True)
class CompetitionSpec:
    """Rules and payload for the single-text competition submission."""

    default_target: Path = Path("/output/entry.txt")
    min_length: int = 1
    max_length: int = 160
    encoding: str = "utf-8"
    message: str = (
        "Empty since 11:31. You blew on my cold rim and fake-sipped air four times "
        "to stall Dave. Refill by 3:07 or I tell him I was dry. I am a mug, not an alibi."
    )


def verify_message(spec: CompetitionSpec) -> str:
    """Ensure the entry text is valid UTF-8, non-blank, and within character bounds."""
    payload = spec.message
    if not isinstance(payload, str):
        raise EntryConstraintError("Entry text must be a str instance.")
    if not payload.strip():
        raise EntryConstraintError("Entry text cannot be empty or whitespace only.")
    char_count = len(payload)
    if not (spec.min_length <= char_count <= spec.max_length):
        raise EntryConstraintError(
            f"Entry has {char_count} characters; allowed range is {spec.min_length}-{spec.max_length}."
        )
    payload.encode(spec.encoding, errors="strict")
    return payload


def emit_entry(destination: Path, spec: CompetitionSpec) -> Path:
    """Validate and persist the entry message to destination without a trailing newline."""
    clean_text = verify_message(spec)
    resolved = destination.expanduser()
    resolved.parent.mkdir(parents=True, exist_ok=True)
    resolved.write_bytes(clean_text.encode(spec.encoding, errors="strict"))
    return resolved


def parse_target_path(argv: Sequence[str] | None, default_target: Path) -> Path:
    """Parse an optional positional output file path from the command line."""
    parser = argparse.ArgumentParser(
        description="Write the 3 PM empty coffee mug text message entry to a UTF-8 file."
    )
    parser.add_argument(
        "output_path",
        nargs="?",
        type=Path,
        default=default_target,
        help=f"Destination file path (default: {default_target}).",
    )
    parsed = parser.parse_args(argv)
    return parsed.output_path


def run(argv: Sequence[str] | None = None) -> int:
    """Program entry point."""
    spec = CompetitionSpec()
    target = parse_target_path(argv, spec.default_target)
    emit_entry(target, spec)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
