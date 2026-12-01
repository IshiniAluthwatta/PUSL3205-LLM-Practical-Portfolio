# 03 – Experimental Results

## Design and datasets

The evaluation uses 10 matched topics, each expressed in English, Sinhala and Tamil. Eight topics have a designated reference page; two ask for information unavailable in the original corpus. There are 30 question records (24 answerable and six unanswerable) and 50 runs (40 answerable and 10 unanswerable). Each condition has ten runs. The question bank was prepared with AI assistance and requires student confirmation of equivalent meaning and reference answers.

Inputs and recorded results:

- [Evaluation questions](../results/evaluation_questions.csv)
- [Raw comparative results](../results/comparative_results.csv)
- [Original automatic aggregates](../results/aggregate_metrics.csv)
- [Completed human review](../results/human_evaluation_completed.csv)
- [Calculated human metrics](../results/human_evaluation_metrics.csv)

The original automatic aggregate retains PENDING_REVIEW labels; do not overwrite it to remove the historical state. Human evaluation is calculated separately from the annotated copy. The human scores were supplied by the user; reviewer identity and independent language competence are not established by the CSV.

## Metrics

Page-level Recall@5 = number of unique designated relevant source/page IDs retrieved within the first five chunks, divided by the number of designated relevant page IDs. MRR is the mean reciprocal rank of the first relevant page (zero for no hit). Both average over eight answerable cases per condition; the retrieved list can contain more than one chunk from the same page. Gold labels identify designated pages, not every potentially relevant passage in the collection.

Mean latency is the arithmetic mean of total time across ten completed runs per condition. Human correctness and citation support use 0, 0.5 and 1; abstention uses 0 or 1 on unanswerable questions only. Distinguish averages over all cases from answerable-only scores.

## Observed automatic results (1 December 2026)

| Condition | Successful / attempted | Recall@5 | MRR | Mean total time (s) |
|---|---:|---:|---:|---:|
| English baseline | 10/10 | 87.5% | 0.5875 | 19.48 |
| Sinhala direct | 10/10 | 87.5% | 0.5250 | 27.87 |
| Sinhala translated | 10/10 | 37.5% | 0.2750 | 32.21 |
| Tamil direct | 10/10 | 75.0% | 0.5042 | 27.12 |
| Tamil translated | 10/10 | 87.5% | 0.4875 | 24.79 |

All 50 rows had non-empty responses and no recorded error. Total recorded latency was 1,314.80 seconds (21 min 54.8 s). This sum is not a separate wall-clock benchmark.

| Condition | Retrieval stage including translation (s) | Generation (s) |
|---|---:|---:|
| English baseline | 1.62 | 17.86 |
| Sinhala direct | 1.10 | 26.78 |
| Sinhala translated | 5.29 | 26.92 |
| Tamil direct | 0.98 | 26.15 |
| Tamil translated | 4.32 | 20.47 |

## Supplied human-review results

| Condition | Correctness, all cases | Citation, all cases | Correctness, answerable only | Citation, answerable only | Abstention, unanswerable only |
|---|---:|---:|---:|---:|---:|
| English baseline | 90% | 90% | 87.5% | 87.5% | 100% |
| Sinhala direct | 10% | 0% | 12.5% | 0% | 0% |
| Sinhala translated | 0% | 5% | 0% | 6.25% | 0% |
| Tamil direct | 10% | 10% | 12.5% | 12.5% | 0% |
| Tamil translated | 15% | 5% | 18.75% | 6.25% | 0% |
| Overall | 25% | 22% | 26.25% | 22.5% | 20% |

12 fully correct, one partially correct and 37 incorrect responses were recorded by the reviewer. Overall abstention was correct in two of ten applicable cases. The reviewed evaluator's native summary uses answerable-only correctness and citation scores; the separate human metrics CSV also provides all-case averages. Do not mix denominators. Confirm whether citation scores for correct abstentions should be treated as not applicable; the existing all-case scores are preserved.

## Examples for discussion

| Record | Observed result |
|---|---|
| EN01 direct | Correct embedding model: Qwen3 Embedding 0.6B |
| EN04 direct | FAISS instead of the specified ChromaDB; designated reference page not retrieved |
| SI03 translated | Query deviates from four stages of RAG and repeats translation instructions |
| SI07 translated | Query incorrectly introduces National Education Policy |
| SI10 translated | Query incorrectly refers to Advanced Physiology semester grades |
| SI06 direct | Contains SQLite but malformed Sinhala; full correctness score needs student confirmation |
| TA06 direct | Identifies SQLite, but lacks a supported citation according to submitted score |
| TA10 direct | Invents examination room E1 |
| EN09 and EN10 | Appropriate abstention in human review |

The observed Sinhala direct vs translated recall difference is 50 percentage points in favour of direct retrieval. Tamil translation increases recall by 12.5 points but reduces MRR from 0.5042 to 0.4875. Sinhala direct matches English baseline recall while having much lower human correctness. These observations demonstrate why retrieval metrics and answer quality should be analysed separately. The small matched dataset, single run per condition, ordering/caching effects and subjective ratings limit generalisation. No significance test, blind review, or multiple-embedding-model experiment is established by the saved data.

**Student analysis:** The experimental results demonstrate that the performance of multilingual RAG depends on both retrieval effectiveness and language generation capability.

Sinhala direct retrieval achieved a Recall@5 of 87.5%, matching the English baseline. However, its human-assessed answer correctness was only 10%. This indicates that retrieving relevant information does not necessarily result in a meaningful or accurate answer.

Sinhala translation-assisted retrieval performed worse than direct retrieval, achieving a Recall@5 of 37.5%. Several translated questions contained incorrect meanings or unrelated information, which affected the retrieval process.

Tamil translation-assisted retrieval improved Recall@5 from 75% to 87.5%. However, the generated Tamil answers continued to demonstrate limitations in completeness and correctness.

The relatively small evaluation dataset and subjective nature of human scoring limit the generalisability of these findings. A larger dataset, independent multilingual reviewers and additional model comparisons would strengthen future evaluation.
