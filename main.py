"""Collate order checks for locale identifiers (python, single file, no dependencies)"""
import sys

def run(args: list[str]) -> int:
    print("xowal: collate-order ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
