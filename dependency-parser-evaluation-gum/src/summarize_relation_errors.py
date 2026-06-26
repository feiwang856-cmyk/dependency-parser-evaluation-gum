#!/usr/bin/env python3
"""Summarize dependency errors by gold relation for aligned four-column files."""

import argparse
import csv
from collections import Counter
from pathlib import Path


def read_rows(path: Path) -> list[list[str]]:
    rows = []
    with path.open(encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            fields = raw.rstrip("\n").split("\t")
            if len(fields) >= 4:
                rows.append(fields[:4])
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--pred", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    gold, pred = read_rows(args.gold), read_rows(args.pred)
    if len(gold) != len(pred):
        raise SystemExit(f"Different row counts: gold={len(gold)}, pred={len(pred)}")

    head_errors, label_errors_correct_head, las_errors = Counter(), Counter(), Counter()
    for g, p in zip(gold, pred):
        relation = g[3]
        head_ok, label_ok = g[2] == p[2], g[3] == p[3]
        if not head_ok:
            head_errors[relation] += 1
        if head_ok and not label_ok:
            label_errors_correct_head[relation] += 1
        if not (head_ok and label_ok):
            las_errors[relation] += 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    relations = sorted(set(head_errors) | set(label_errors_correct_head) | set(las_errors))
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["gold_relation", "head_errors", "label_errors_given_correct_head", "total_las_errors"])
        for relation in relations:
            writer.writerow([relation, head_errors[relation], label_errors_correct_head[relation], las_errors[relation]])
    print(f"Wrote {len(relations)} relation rows to {args.output}")


if __name__ == "__main__":
    main()
