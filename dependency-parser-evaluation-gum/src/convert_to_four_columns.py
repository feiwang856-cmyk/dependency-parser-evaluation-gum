#!/usr/bin/env python3
"""Convert standard CoNLL-U to FORM, UPOS, HEAD, DEPREL TSV."""

import argparse
import csv
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    rows = []
    with args.input.open(encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.split("\t")
            if len(fields) < 10 or not fields[0].isdigit():
                continue
            rows.append([fields[1], fields[3], fields[6], fields[7]])

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle, delimiter="\t", lineterminator="\n").writerows(rows)
    print(f"Wrote {len(rows)} tokens to {args.output}")


if __name__ == "__main__":
    main()
