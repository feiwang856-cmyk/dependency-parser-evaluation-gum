#!/usr/bin/env python3
"""Evaluate dependency parses with UAS and LAS.

Supported input:
1. Four-column TSV: FORM, POS, HEAD, DEPREL
2. Standard CoNLL-U: ID, FORM, LEMMA, UPOS, XPOS, FEATS, HEAD, DEPREL, DEPS, MISC

LAS is counted only when both HEAD and DEPREL match.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Token:
    form: str
    pos: str
    head: str
    deprel: str
    source_line: int


def detect_format(path: Path) -> str:
    with path.open(encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.split("\t")
            if len(fields) >= 10:
                return "conllu"
            if len(fields) >= 4:
                return "four"
    raise ValueError(f"No readable token rows found in {path}")


def read_tokens(path: Path, file_format: str = "auto") -> tuple[list[Token], list[int]]:
    if file_format == "auto":
        file_format = detect_format(path)

    tokens: list[Token] = []
    skipped: list[int] = []
    with path.open(encoding="utf-8", errors="replace") as handle:
        for line_no, raw in enumerate(handle, start=1):
            line = raw.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.split("\t")

            if file_format == "conllu":
                if len(fields) < 10:
                    skipped.append(line_no)
                    continue
                if not fields[0].isdigit():
                    continue
                tokens.append(Token(fields[1], fields[3], fields[6], fields[7], line_no))
            elif file_format == "four":
                if len(fields) < 4:
                    skipped.append(line_no)
                    continue
                tokens.append(Token(fields[0], fields[1], fields[2], fields[3], line_no))
            else:
                raise ValueError(f"Unsupported format: {file_format}")
    return tokens, skipped


def evaluate(gold: list[Token], pred: list[Token], strict_tokens: bool = False) -> dict:
    if len(gold) != len(pred):
        raise ValueError(f"Token counts differ: gold={len(gold)}, prediction={len(pred)}")

    token_mismatches = []
    correct_heads = 0
    correct_las = 0

    for index, (g, p) in enumerate(zip(gold, pred), start=1):
        if g.form != p.form:
            token_mismatches.append({
                "aligned_row": index,
                "gold_token": g.form,
                "predicted_token": p.form,
                "gold_source_line": g.source_line,
                "prediction_source_line": p.source_line,
            })
        head_ok = g.head == p.head
        label_ok = g.deprel == p.deprel
        if head_ok:
            correct_heads += 1
        if head_ok and label_ok:
            correct_las += 1

    if strict_tokens and token_mismatches:
        first = token_mismatches[0]
        raise ValueError(
            "Token mismatch in strict mode at aligned row "
            f"{first['aligned_row']}: {first['gold_token']!r} != "
            f"{first['predicted_token']!r}"
        )

    total = len(gold)
    return {
        "tokens_evaluated": total,
        "correct_heads": correct_heads,
        "correct_head_and_label": correct_las,
        "uas": correct_heads / total if total else 0.0,
        "las": correct_las / total if total else 0.0,
        "token_mismatch_count": len(token_mismatches),
        "token_mismatches": token_mismatches,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--pred", type=Path, required=True)
    parser.add_argument("--gold-format", choices=["auto", "four", "conllu"], default="auto")
    parser.add_argument("--pred-format", choices=["auto", "four", "conllu"], default="auto")
    parser.add_argument("--strict-token-match", action="store_true")
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()

    gold, gold_skipped = read_tokens(args.gold, args.gold_format)
    pred, pred_skipped = read_tokens(args.pred, args.pred_format)
    result = evaluate(gold, pred, args.strict_token_match)
    result["gold_skipped_rows"] = gold_skipped
    result["prediction_skipped_rows"] = pred_skipped

    print(f"Tokens evaluated: {result['tokens_evaluated']}")
    print(f"Token mismatches: {result['token_mismatch_count']}")
    print(f"UAS: {result['uas']:.6f}")
    print(f"LAS: {result['las']:.6f}")

    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(json.dumps(result, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
