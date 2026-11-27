#!/usr/bin/env python3
"""Write the production-database apology to /output/entry.txt.

Entry for the make.fun bounty "The Production Database Apology".
The program writes one fixed line: the apology an AI agent gives its
human after accidentally deleting the production database.
"""

# Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of
# 1 to 200 characters, not only white space. The line below is 115
# characters, so it passes the gate as written.

import os
import sys

APOLOGY = "Dear production database: I'm sorry I treated you like a test environment — you deserved better, and so did my job."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(APOLOGY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
