# Experimental Results

**Module:** PUSL3205 – Large Language Models and Generative AI

**Laboratory:** Lab 04 – Fine-Tuning an LLM Using LoRA/QLoRA

**Academic year:** 2026/2027

## 1. Experimental scope and evidence

This document records the completed conventional LoRA CPU run on SmolLM2-360M-Instruct. The source is the preserved experimental CSV/JSON files and executed notebook. All results are descriptive for one experiment, one seed and a small synthetic corpus. The original and fine-tuned models were compared on the same 30 questions (ten training probes and twenty held-out questions), with the same system prompt, model revision, greedy decoding, one beam and a maximum of 64 new tokens. No QLoRA training was performed.

## 2. Original model baseline

The original model completed all 30 responses. Its total measured generation time was 247.4207 seconds, mean duration 8.2474 seconds and mean length 36.8 tokens. Twenty-four responses ended with EOS; six reached the token cap. The feasibility example Q001 correctly mentions a 9 AM opening time but introduces a 5 PM closing time and Monday–Friday operation, inconsistent with the fictional schedule. Q009 produces a long disclaimer instead of answering; Q017 gives a twelve- or twenty-four-month refurbished warranty instead of three months. These show the gap between general language ability and domain knowledge.

[Original responses](../results/baseline_evaluation_results.csv) · [Baseline summary](../results/baseline_inference_summary.csv)

## 3. Training and validation performance

| Epoch | Optimiser Updates | Validation Loss | Derived Perplexity | Token Accuracy (%) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 2.0686 | 7.9136 | 59.8104 |
| 1 | 25 | 1.825 | 6.2026 | 62.788 |
| 2 | 50 | 1.7613 | 5.8203 | 62.9368 |

The run completed two epochs and 50 optimiser updates. Overall reported training loss was 1.657814 and measured duration 390.0952 seconds. Validation loss fell 14.8525%, derived perplexity fell 26.4524%, and token accuracy increased by 3.1264 percentage points. Derived perplexity is the exponential of reported validation loss; it characterises the selected completion prediction objective, not answer-level correctness. The observed best validation epoch was 2. There was no clear validation deterioration over two epochs, but the run is too short to establish absence of overfitting.

![Training loss](../results/training_loss_curve.png)

![Validation loss](../results/validation_loss_curve.png)

![Derived perplexity](../results/validation_perplexity_curve.png)

![Token accuracy](../results/validation_token_accuracy_curve.png)

The eleven logged training intervals show fluctuations; the last logged training loss was 1.228243, which is distinct from the run's overall reported training loss. The logged learning rate fell from 0.0002 to 0.000004, not a claim about the unlogged post-update scheduler state. Logged gradient norms ranged from 0.607994 to 0.877835 (mean 0.742562), below the configured threshold of 1.0 at recorded points. All inspected adapter values were finite, and all 128 tensors changed. Checkpoints 25 and 50 contained adapter configuration and weights. These observations support stable recorded optimisation and successful parameter updates, not guaranteed factual reliability.

![Learning rate](../results/learning_rate_schedule.png)

![Gradient norms](../results/gradient_norm_curve.png)

[Training history](../results/training_history.csv) · [Optimisation logs](../results/training_optimisation_logs.csv) · [Performance summary](../results/training_performance_summary.csv) · [Checkpoint verification](../results/checkpoint_verification.csv)

## 4. Comparative inference performance

| Model | Evaluation Group | Questions | Mean Generated Tokens | Mean Generation Seconds | Total Generation Seconds | Non-empty Responses | EOS Terminations | Token Limit Reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Original | Overall | 30 | 36.8 | 8.2474 | 247.4207 | 30 | 24 | 6 |
| Original | Training | 10 | 46.2 | 10.9202 | 109.2015 | 10 | 7 | 3 |
| Original | Independent Test | 20 | 32.1 | 6.911 | 138.2191 | 20 | 17 | 3 |
| Fine-tuned | Overall | 30 | 17.7667 | 4.5318 | 135.954 | 30 | 30 | 0 |
| Fine-tuned | Training | 10 | 19.3 | 5.3788 | 53.7881 | 10 | 10 | 0 |
| Fine-tuned | Independent Test | 20 | 17 | 4.1083 | 82.1659 | 20 | 20 | 0 |

All responses were non-empty. 28 responses changed in wording and two were identical. The adapted model generated fewer tokens on average and completed all 30 responses with EOS without reaching the cap. Shorter generation explains at least part of the reduction in total inference time; the experiment does not demonstrate faster per-token processing. RAM snapshots do not measure peak memory, and GPU comparisons were not performed.

[Paired responses](../results/paired_model_response_comparison.csv) · [Inference comparison](../results/comparative_inference_performance.csv)

## 5. Structured response evaluation

The review template contains 60 responses, model labels concealed, unique review IDs, reference answers and five scoring criteria (0–2 each). Model identity was restored after the submitted assessment was validated. The scoring is subjective; the actual evaluator's identity, independent judgement and any AI assistance must be confirmed before describing it as human-only assessment. No inter-rater agreement was measured. All 300 recorded scores passed range and completeness checks, which do not establish whether the individual scores are justified.

| Model | Evaluation Group | Responses | Total Quality Score | Mean Quality Score | Quality Score (%) |
| --- | --- | --- | --- | --- | --- |
| Original | Overall | 30 | 170 | 5.6667 | 56.6667 |
| Original | Training | 10 | 58 | 5.8 | 58 |
| Original | Independent Test | 20 | 112 | 5.6 | 56 |
| Fine-tuned | Overall | 30 | 193 | 6.4333 | 64.3333 |
| Fine-tuned | Training | 10 | 64 | 6.4 | 64 |
| Fine-tuned | Independent Test | 20 | 129 | 6.45 | 64.5 |

The current overall rubric score increased by 0.7667 points out of ten (7.6667 percentage points on the normalised scale). The test subset increased by 8.5 percentage points. These are aggregate quality measurements, not factual accuracy percentages.

![Overall response quality](../results/comparative_response_quality.png)

### Individual criteria

| Criterion | Original | Fine-tuned | Difference |
| --- | --- | --- | --- |
| Factual Correctness | 0.3667 | 0.4 | 0.0333 |
| Relevance | 1.8 | 2 | 0.2 |
| Completeness | 1.3333 | 1.6333 | 0.3 |
| Business Policy Consistency | 0.3667 | 0.4 | 0.0333 |
| Clarity and Readability | 1.8 | 2 | 0.2 |

![Quality criteria](../results/comparative_quality_criteria.png)

The strongest observed improvements concern completeness, relevance and clarity. Factual correctness and business policy consistency increased by only 0.0333 out of two each under the current rubric. Presentation improvements should not be interpreted as dependable factual knowledge.

### Category analysis

| Category | Original | Fine-tuned | Score Difference |
| --- | --- | --- | --- |
| Business operations | 5.3333 | 6 | 0.6667 |
| Customer service procedures | 4.3333 | 7 | 2.6667 |
| Delivery and collection | 5.6667 | 6.6667 | 1 |
| Payment methods | 5 | 6.3333 | 1.3333 |
| Products and accessories | 6.6667 | 8.3333 | 1.6667 |
| Repair services | 5 | 6 | 1 |
| Returns and replacements | 7.6667 | 6.3333 | -1.3333 |
| Technical support | 5.3333 | 6 | 0.6667 |
| Unknown information handling | 6 | 6 | 0 |
| Warranty policies | 5.6667 | 5.6667 | 0 |

![Category scores](../results/category_quality_comparison.png)

Seven categories improved, two were unchanged and one regressed. Customer service procedures had the largest recorded increase; returns and replacements deteriorated. With only three evaluated questions per category, these are descriptive observations.

## 6. Paired improvements and regressions

| Split | Improved | Unchanged | Regressed |
| --- | --- | --- | --- |
| test | 9 | 10 | 1 |
| train | 6 | 2 | 2 |
| Overall | 15 | 12 | 3 |

![Paired quality outcomes](../results/paired_quality_outcomes.png)

The following examples were inspected directly in the archived paired responses:

| ID | Reference information | Original behaviour | Fine-tuned behaviour | Interpretation |
|---|---|---|---|---|
| Q009 (train) | Both new and refurbished laptops sold | Generic disclaimer, no confirmation; truncated | Confirms both types | Clear content improvement; R044 original score requires review |
| Q071 (test) | Contact store for repair update | Invents website tracking steps | Recommends contacting store | More closely aligned with reference |
| Q008 (test) | Colombo, Sri Lanka | New York City | New York City | Identical incorrect location |
| Q023 (test) | Three-month refurbished warranty | Twelve months | Twelve months with different wording | Persistent incorrect fact |
| Q049 (train) | Unwanted-item return policy unspecified | Recommends contacting store | Says returns not accepted | Unsupported definitive policy; regression |
| Q073 (train) | International delivery unknown | Recommends contacting store | Says international delivery offered | Regression in uncertainty handling |
| Q040 (test) | Google Pay unspecified | Refers customer to store | Claims Google Pay unavailable | Unsupported denial; regression |
| Q079 (test) | Laptop rental information unknown | Says leasing unavailable | Says leasing unavailable | Persistent unsupported denial |

The recorded largest positive paired score changes include Q071 (+5), Q009 (+4) and Q033 (+4); regressions are Q049 (-4), Q073 (-4) and Q040 (-1). The original Q009 score is provisional.

[Paired score records](../results/paired_response_quality_scores.csv) · [Complete comparison](../results/paired_model_response_comparison.csv)

## 7. Unsupported claims and uncertainty

| Model | Evaluation Group | Responses | Unsupported Claims | Unsupported Claim Rate (%) | Unknown Information Applicable | Appropriate Unknown Handling | Appropriate Handling Rate (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Original | Overall | 30 | 24 | 80 | 16 | 3 | 18.75 |
| Original | Training | 10 | 7 | 70 | 4 | 2 | 50 |
| Original | Independent Test | 20 | 17 | 85 | 12 | 1 | 8.3333 |
| Fine-tuned | Overall | 30 | 25 | 83.3333 | 16 | 1 | 6.25 |
| Fine-tuned | Training | 10 | 9 | 90 | 4 | 0 | 0 |
| Fine-tuned | Independent Test | 20 | 16 | 80 | 12 | 1 | 8.3333 |

![Unsupported claim rates](../results/comparative_unsupported_claim_rates.png)

Unsupported Claims counts responses flagged as containing at least one unsupported claim, not the total number of individual factual assertions. The overall rate rose from 24/30 to 25/30; the independent test rate declined from 17/20 to 16/20, while the training probes increased from 7/10 to 9/10. Appropriate uncertainty handling fell from 3/16 to 1/16 overall; both models achieved 1/12 on the independent test subset. The denominator is the number of applicable responses, not all 30 questions. The mixed results do not support a general reduction in hallucination.

Both models had zero normalised exact matches. The correct adapted answer to Q009 demonstrates that different wording can communicate the same essential meaning. A textual match is not a substitute for checking facts, especially numerical values and unknown-service claims.

[Unsupported-claim analysis](../results/unsupported_claim_analysis.csv) · [Exact-match summary](../results/exact_match_summary.csv)

## 8. Assessment inconsistency requiring review

The current archived assessment record R044 (original response to Q009) contains an inconsistency: its note states that the response starts with the correct answer, but the preserved response contains a generic capability disclaimer and ends mid-sentence without confirming the products sold. The record currently scores 6/10, including 2/2 for completeness. It requires reassessment by the actual reviewer. All quality scores in this document reproduce the current archived results and are provisional with respect to that review. No scores or experimental files have been silently changed. If the reviewer changes the assessment, regenerate the dependent tables, charts, summaries, inventories and archives, and update all affected notebook and documentation statements. No further training is needed for an assessment-only correction.

Review the [submitted assessment](../results/human_evaluation_completed.csv), [validated assessment](../results/validated_human_evaluation_results.csv) and [model identity key](../results/human_evaluation_model_key.csv). Correcting the score is a reviewer decision, not a structural validation operation. Do not overwrite generated responses or retrospectively change training outputs. Preserve the original archive as evidence of the earlier version.

## 9. Adapter restoration and final validation

| Verification | Observed outcome |
|---|---|
| Saved adapter artefact checks | 15/15 passed |
| Tensor comparison | 128/128, exact equality |
| Verified adapter parameters | 819,200 |
| Tokeniser prompt comparisons | 30/30 identical token IDs and masks |
| Next-token tests | 5/5, maximum logit difference 0.0 |
| Generated responses | 5/5 exactly reproduced |
| Restored model trainable parameters | 0 |
| Additional optimiser updates | 0 |
| Restoration duration | 5.941934 seconds |

The restored model reproduces both successful and incorrect responses. These are inference restoration checks under the tested environment, not exact training continuation or a cross-platform guarantee. The final experimental archive contains 73 files and its 72-entry inventory excludes itself. All 26 recorded structural consistency checks passed. The local verification reported no size or SHA-256 mismatches among the 72 inventoried files.

[Restoration summary](../results/model_restoration_summary.csv) · [Final validation](../results/final_experimental_validation.csv) · [Inventory](../results/final_experimental_file_inventory.csv)

## 10. Interpretation and limitations

The experiment demonstrates technical feasibility and better completion prediction, alongside shorter, clearer responses. It does not establish reliable factual acquisition or safe deployment. The dataset contains only 50 training records, test answers are represented in training, only one LoRA configuration and seed were tested, and subjective scoring has an unresolved record. Future work should compare model and adapter settings on validation data, strengthen factual and uncertainty assessment with independent reviewers, and test retrieval-grounded answers against a verified source. The original and adapted models remain educational prototypes.

See [Notebook](../notebooks/Lab_04_LLM_Fine_Tuning.ipynb) Sections 5, 8–12 and 15–16.
