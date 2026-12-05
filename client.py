#!/usr/bin/env python3
"""mod-black-russia-2026 helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "npcs-91b1d6"
TOPICS = ['core', 'utils', 'misc']


def summarize(rows) -> dict:
    total = sum(len(k) + len(v) for k, v in rows)
    return {"rows": len(rows), "chars": total, "build": BUILD}

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# page-npcs-91b1d6
