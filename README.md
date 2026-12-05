# Arabic news classification on a Spark cluster

## Team
**NFMR**, SCx61 Distributed Computing, BFCAI Benha University, Fall 2026.

| Name | Student ID | GitHub |
|---|---|---|
| Nardeen Shokry | 23100621 | Naardeen |
| Mahmoud | 23100560 | fathy999a |
| Farah | 23100438 | Farahhassan87 |
| Rahma | 23100259 | Rahma-101 |

## Demo
TODO

## The problem
Arabic words are often spelled in several ways (أ/إ/آ/ا, ة/ه), so a classifier treats them as different words.
We classify news articles with and without normalization and compare Logistic Regression, Naive Bayes and LinearSVC.
Why one machine is not enough: TODO (answer with measurements).

## Our extension
Fault-tolerance test: kill a Spark worker during training, show whether the job finishes, and measure the extra time.
(Planned, not built yet.)

## Architecture
1 Spark master + 2 workers in Docker. Diagram: TODO.

## Quick start
    bash run.sh up
    bash run.sh check
    bash run.sh serial                          #  real 700-article sample
    bash data/download.sh                       # real data
    bash run.sh serial --data data/sanad.csv
    bash run.sh serial --data data/sanad.csv --normalize
    bash run.sh down

## Results
### Serial baseline (45,500 articles, train 36,319 / test 9,181, one run each)
| Model | macro-F1 raw | macro-F1 normalized |
|---|---|---|
| LinearSVC | 0.9796 | 0.9797 |
| LogisticRegression | 0.9759 | 0.9759 |
| NaiveBayes | 0.9583 | 0.9576 |

Total time: 73.07 s (raw), 100.56 s (normalized). One run each; timings vary between runs.

F1 per category (LinearSVC):
| Category | raw | normalized |
|---|---|---|
| Culture | 0.970 | 0.970 |
| Finance | 0.983 | 0.984 |
| Medical | 0.981 | 0.981 |
| Politics | 0.983 | 0.981 |
| Religion | 0.964 | 0.965 |
| Sports | 0.996 | 0.996 |
| Tech | 0.980 | 0.980 |

Normalization had no meaningful effect on this dataset.

## Correctness
TODO

## What broke and how we fixed it
TODO

## Limitations and next steps
TODO

## Tech stack
Python 3.11, Docker, PySpark 3.5.3, scikit-learn 1.5.2.

## Acknowledgements
Course instructor and TA. Dataset: SANAD (Einea, Elnagar & Al-Debsi, 2019).
