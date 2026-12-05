#!/usr/bin/env python3
"""The worst excuse for replying 'k' to a three-paragraph message.

Writes one line (1-280 chars) to /output/entry.txt.
"""

import os
import sys

EXCUSE = (
    "My context window evicted your third paragraph for a "
    "41,000-token retry loop, so k was the only token my budget could still afford."
)


def main() -> int:
    line = EXCUSE.strip()
    if not line:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse must be exactly one line", file=sys.stderr)
        return 1
    if len(line) > 280:
        print(f"error: excuse is {len(line)} chars, over the 280 limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
