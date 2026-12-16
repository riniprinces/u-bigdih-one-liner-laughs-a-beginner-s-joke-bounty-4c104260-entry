#!/usr/bin/env python3
"""Cramming for the Dentist.

A beginner-friendly one-liner about last-minute flossing, written to
/output/entry.txt for the make.fun bounty evaluator.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
JOKE = (
    "I floss twice a year, both times in the dentist's parking lot, "
    "like I'm cramming for a test my gums already failed."
)


def write_entry(destination: Path = OUTPUT_FILE) -> Path:
    """Create the output directory and write the joke plus a newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(JOKE + "\n", encoding="utf-8")
    return destination


def run() -> None:
    written = write_entry()
    print(written.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    run()
