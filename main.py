#!/usr/bin/env python3
"""Write the out-of-office entry to $OUTPUT_DIR/entry.txt."""
import os
import sys

ENTRY = "Away until Monday. I've forwarded you to my future self, who already resents you."


def main() -> int:
    if not ENTRY.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    n = len(ENTRY)
    if not 1 <= n <= 160:
        print(f"LEN={n} out of range 1..160", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"LEN={n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
