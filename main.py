#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""1% and Judging You: one line from your phone battery's point of view."""

from pathlib import Path

LINE = (
    "You call me dramatic for dying at 20%, yet you only feed me when "
    "I'm screaming, then unplug me at 47% like I'm a part-time employee."
)


def main() -> None:
    """Write the battery's verdict to /output/entry.txt (fallback ./entry.txt)."""
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
