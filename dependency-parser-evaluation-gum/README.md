# Dependency Parser Evaluation on UD English GUM

Course project comparing **Stanford CoreNLP** and **UUParser** on dependency parsing,
using Unlabeled Attachment Score (UAS), Labeled Attachment Score (LAS), and qualitative
error analysis.

**Authors:** Fei Wang and Xiaotian Luo  
**Project date:** March 2024  
**Dataset:** UD English GUM

## Results

| Parser | UAS | LAS | Reproducibility status |
|---|---:|---:|---|
| CoreNLP | 0.69 | 0.61 | Reproduced from retained gold and prediction files |
| UUParser | 0.86 | 0.83 | Preserved from the final report; final prediction file was not retained |

The retained CoreNLP files reproduce:

- UAS: **0.692732**
- LAS: **0.609821**
- Tokens evaluated: **19,937**
- Head errors: **6,126**

LAS is counted only when both the predicted head and dependency relation match.

![Reported UAS and LAS](results/figures/reported_scores.png)

## Reproducibility note

The original UUParser prediction output used for the final report could not be recovered.
For transparency, the UUParser scores and error counts are labeled as **report-only**.
This repository does not claim to independently reproduce those values.

The final CoreNLP prediction file, aligned four-column gold file, original report, and
evaluation workflow are retained. Early spaCy experiments are archived separately and
were not part of the final CoreNLP-versus-UUParser comparison.

## Repository structure

```text
dependency-parser-evaluation-gum/
├── README.md
├── PROJECT_NOTES.md
├── DATA_AND_LICENSE.md
├── GITHUB_SETUP.md
├── report/
│   └── final_project_report.pdf
├── data/
│   ├── evaluation/
│   └── samples/
├── src/
├── tests/
├── results/
└── archive/
```

## Run the evaluation

Python 3.10 or later is recommended. The evaluation scripts use only the Python
standard library.

```bash
python src/evaluate.py \
  --gold data/evaluation/gum_test_gold_4col.tsv \
  --pred data/evaluation/corenlp_test_predictions_4col.tsv
```

Expected output:

```text
Tokens evaluated: 19937
Token mismatches: 46
UAS: 0.692732
LAS: 0.609821
```

Run tests:

```bash
python -m unittest discover -s tests
```

## Four-column format

The cleaned evaluation files use:

```text
FORM    POS    HEAD    DEPREL
```

The original experiment flattened sentence boundaries during preprocessing. The
repository therefore reproduces the archived line-aligned evaluation rather than
presenting it as a new sentence-level benchmark.

## Main findings

The report found that UUParser achieved higher attachment scores than CoreNLP.
The qualitative analysis identified head attachment, subject-verb relations,
object-verb relations, modifier attachment, long-distance dependencies, and
tokenization alignment as important sources of error.

Two examples discussed in the report concern the sentence:

> Results from a nationally representative sample of adults have been the focus of much social science research.

The analysis highlights the label assigned to *much* and the attachment of *social*
within *social science research*.

## Attribution

The code and report are presented as course-project material by both listed authors.
Dataset attribution and license notes are provided in `DATA_AND_LICENSE.md`.
