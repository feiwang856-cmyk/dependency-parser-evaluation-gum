#!/usr/bin/env python3
"""Compare token strings in two four-column evaluation files."""

import argparse
import csv
from pathlib import Path


def read_rows(path: Path) -> list[list[str]]:
    rows = []
    with path.open(encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            if not raw.strip():
                continue
            fields = raw.rstrip("\n").split("\t")
            if len(fields) >= 4:
                rows.append(fields[:4])
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--pred", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    gold = read_rows(args.gold)
    pred = read_rows(args.pred)
    if len(gold) != len(pred):
        raise SystemExit(f"Different row counts: gold={len(gold)}, pred={len(pred)}")

    mismatches = [(i, g[0], p[0]) for i, (g, p) in enumerate(zip(gold, pred), 1) if g[0] != p[0]]
    print(f"Rows compared: {len(gold)}")
    print(f"Token mismatches: {len(mismatches)}")
    for row in mismatches[:20]:
        print(f"{row[0]}: {row[1]!r} != {row[2]!r}")

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["aligned_row", "gold_token", "predicted_token"])
            writer.writerows(mismatches)


if __name__ == "__main__":
    main()
