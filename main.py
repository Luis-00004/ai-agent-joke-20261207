#!/usr/bin/env python3
"""Print the one-line entry (stdlib only)."""

import sys


def main() -> int:
    with open("entry.txt", encoding="utf-8") as f:
        sys.stdout.write(f.read())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
