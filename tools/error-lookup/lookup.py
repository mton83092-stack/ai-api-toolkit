#!/usr/bin/env python3
"""Look up an AI API error code offline."""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(HERE, "error-codes.csv"), encoding="utf-8") as f:
        return {r["code"]: r for r in csv.DictReader(f)}


def main():
    if len(sys.argv) < 2:
        rows = load()
        print("usage: lookup.py <code>   e.g. 429")
        print("codes:", ", ".join(sorted(rows, key=int)))
        return 0
    code = sys.argv[1].strip()
    row = load().get(code)
    if not row:
        print(f"{code}: not in table (falls back to 5xx/upstream rules)")
        return 1
    print(f'{code}  layer: {row["layer"]:<11} retry: {row["retry"]}')
    print(f'meaning: {row["meaning"]}')
    print(f'first:   {row["first_action"]}')
    return 0


if __name__ == "__main__":
    sys.exit(main())
