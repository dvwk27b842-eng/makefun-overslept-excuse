#!/usr/bin/env python3
"""Write one funny excuse for oversleeping to /output/entry.txt."""

import os

LINE = "My smartwatch scored my sleep 42 at 7, so I stayed in bed to retake the exam."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    # Keep the file exactly the one line: no trailing newline is added.

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
