#!/usr/bin/env python3
"""Write one funny, wholesome prediction about life in 2030."""

import os

LINE = (
    "In 2030, Grandma will name every delivery drone, wave at them "
    "daily, and insist the skinny one stay for soup."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
