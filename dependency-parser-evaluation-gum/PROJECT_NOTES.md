# Project Notes

## Recovered final results

| Parser | UAS | LAS |
|---|---:|---:|
| CoreNLP | 0.69 | 0.61 |
| UUParser | 0.86 | 0.83 |

## Recovered materials

- Final project report
- CoreNLP prediction output
- Four-column gold evaluation data
- Original preprocessing and scoring scripts
- Several early spaCy experiments

## Missing material

The final UUParser prediction file was not recovered. No substitute or fabricated
prediction file has been created. UUParser results are explicitly marked as report-only.

## Evaluation correction

An early scoring script counted dependency labels independently of head correctness.
The cleaned evaluator follows the standard LAS definition: both HEAD and DEPREL must
match.

Retained CoreNLP files produce:

- Evaluated rows: 19937
- UAS: 0.692732
- LAS: 0.609821
- Malformed source rows removed in matched pairs: 36
- Token-string mismatches disclosed in results: 46

## spaCy archive

spaCy was explored during an earlier phase but was not part of the final comparison.
Selected scripts are retained under `archive/spacy_exploration/`.
