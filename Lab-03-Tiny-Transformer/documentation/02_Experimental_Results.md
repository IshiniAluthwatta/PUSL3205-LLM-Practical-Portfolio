# Experimental Results

**Module:** PUSL3205 – Large Language Models and Generative AI
**Laboratory:** Lab 03 – Developing a Tiny Transformer Language Model
**Academic year:** 2026/2027

## 1. Scope and experimental evidence

The practical investigates character-level next-token prediction using a small Transformer trained from randomly initialised parameters on TinyStories. The experiments examine predictive performance, architectural configuration, computational requirements, text generation and model restoration. The measurements below are drawn from the [completed notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb) and exported results, rather than estimates or proposed outcomes.

The introductory reference exercise and the main TinyStories experiments use different datasets and configurations. Their losses should not be compared as if they were results from the same evaluation task.

## 2. Introductory reference experiment

The lecturer-provided `transformer_practice.py` was executed successfully. It uses repeated short sentences to demonstrate character encoding, masked attention, optimisation and autoregressive generation.

| Measurement | Recorded result |
|---|---:|
| Vocabulary size | 19 |
| Dataset tokens | 19,400 |
| Optimisation iterations | 1,000 |
| Loss at step 0 | 3.1343 |
| Loss at step 100 | 1.0845 |
| Loss at step 500 | 0.1580 |
| Last logged loss (step 900) | 0.0859 |
| Subprocess duration | 14.95 seconds |
| Exit code | 0 |

The declining loss demonstrates learning of the repeated sentence patterns. There is no recorded independent validation result for this exercise, and its last logged loss is not necessarily the loss after the final update. Successful generation from this small corpus does not establish generalisation to unseen stories.

## 3. Main experimental setup

| Property | Recorded configuration |
|---|---|
| Dataset | `roneneldan/TinyStories`, first 1,000 training records |
| Training / validation stories | 900 / 100 |
| Exact overlapping stories | 0 |
| Mean story length | 941.64 characters |
| Training / validation corpus tokens | 844,154 / 98,484 |
| Vocabulary | 76 tokens (75 training characters and one unknown token) |
| Unknown corpus tokens | 0 in either subset |
| Execution environment | Google Colab, NVIDIA Tesla T4 GPU |
| Random seed | 42 |
| Batch size / context length | 32 / 64 characters |
| Embedding / feed-forward dimensions | 64 / 128 |
| Dropout | 0.0 |
| Optimiser | AdamW |
| Learning rate / weight decay | 0.001 / 0.01 |
| Training epochs / iterations per epoch | 15 / 100 |
| Evaluation batches | 20 per split per evaluation |

Each configuration received 1,500 optimisation updates. An epoch in this experiment consists of 100 randomly sampled batches, not a complete pass through the training corpus. Each update processes 2,048 target positions; across training this amounts to 3,072,000 sampled target positions per model, including repeated positions.

Evaluation uses fixed seeded samples from the training and validation corpora. These provide a consistent basis for comparison but are not an exhaustive assessment of either corpus. The validation subset was created from the selected training records; it is not the official TinyStories validation split.

## 4. Evaluation methodology

Cross-entropy measures the average negative log probability assigned to the correct next-character targets. Perplexity is `exp(cross-entropy loss)` and is reported at character level. Lower values indicate improved predictive performance when evaluated with the same vocabulary and sampling protocol. Perplexity is not a direct measure of grammar, factual accuracy or narrative quality.

The training history distinguishes the mean loss observed during optimisation from the training evaluation loss measured after the updates using fixed evaluation batches. The generalisation gap is validation loss minus training evaluation loss. Epoch 0 represents evaluation before optimisation; its training-update loss is intentionally missing.

## 5. Baseline model results

| Metric | Recorded value |
|---|---:|
| Trainable parameters | 80,844 |
| Initial training evaluation loss | 4.4929 |
| Initial validation loss | 4.4964 |
| Validation loss after epoch 1 | 2.5129 |
| Final mean training-update loss | 1.5757 |
| Final training evaluation loss | 1.5545 |
| Final validation loss | 1.5533 |
| Validation loss reduction | 65.45% |
| Initial validation perplexity | 89.6909 |
| Final validation perplexity | 4.7271 |
| Perplexity reduction | 94.73% |
| Final generalisation gap | -0.0012 |
| Best observed validation epoch | 15 |
| Recorded training and evaluation duration | 12.0665 seconds |

The largest reduction in validation loss occurred in the first epoch, followed by smaller improvements. The exported history shows a decrease in validation loss at every recorded epoch. The final training evaluation loss and validation loss are close, with no clear evidence of substantial overfitting in the sampled evaluations. A small negative gap does not prove that the model generalises to all unseen text.

![Baseline training and validation learning curves](../results/baseline_learning_curves.png)

![Baseline validation perplexity](../results/baseline_validation_perplexity.png)

![Baseline generalisation gap](../results/baseline_generalisation_gap.png)

Evidence: [training history](../results/baseline_training_history.csv) and [performance summary](../results/baseline_performance_summary.csv).

## 6. Comparative architecture experiments

The baseline was compared with two alternative configurations. Experiment B changes the number of attention heads; Experiment C changes the number of Transformer layers. The remaining main architecture and training settings are maintained.

| Metric | A – Baseline | B – More Heads | C – More Layers |
|---|---:|---:|---:|
| Attention heads | 2 | 4 | 2 |
| Transformer layers | 2 | 2 | 4 |
| Trainable parameters | 80,844 | 80,844 | 147,788 |
| Initial validation loss | 4.4964 | 4.4970 | 4.4211 |
| Final mean training-update loss | 1.5757 | 1.5880 | 1.4661 |
| Final training evaluation loss | 1.5545 | 1.5750 | 1.4487 |
| Final validation loss | 1.5533 | 1.5631 | 1.4476 |
| Final validation perplexity | 4.7271 | 4.7736 | 4.2531 |
| Final generalisation gap | -0.0012 | -0.0119 | -0.0010 |
| Best observed epoch | 15 | 15 | 15 |
| Training and evaluation duration (s) | 12.0665 | 12.4938 | 19.6629 |

### 6.1 Effect of attention-head count

Experiment B retains a total embedding dimension of 64, so changing from two to four heads reduces the dimensions per head from 32 to 16 without changing the number of trainable parameters. Its final validation loss is approximately 0.0098 higher than the baseline. This is evidence that the four-head configuration did not improve performance in this particular run. Reduced head dimensionality is a possible explanation, but the individual attention heads were not directly analysed and multiple seeds were not tested.

### 6.2 Effect of Transformer depth

Experiment C achieves the lowest measured validation loss and perplexity. Relative to the baseline it uses 66,944 additional trainable parameters (approximately 82.8% more) and takes approximately 63% longer in the recorded environment. Its final validation loss is approximately 6.8% lower than the baseline and its character-level perplexity approximately 10.0% lower.

The observed improvement is consistent with additional representational capacity, but the experiment does not isolate depth from the corresponding parameter and compute increase. Equal update counts do not imply equal computational cost. A single timing measurement also cannot establish consistent hardware efficiency.

### 6.3 Comparative learning curves

![Comparative training losses](../results/model_comparison_training_loss.png)

![Comparative validation losses](../results/model_comparison_validation_loss.png)

![Comparative validation perplexity](../results/model_comparison_perplexity.png)

All three validation histories decline at every recorded epoch and reach their lowest observed loss at epoch 15. Experiment C is the strongest configuration by the measured validation loss, while the baseline remains an economical alternative when model size and training duration matter.

Evidence: [configuration comparison](../results/model_configuration_comparison.csv), [four-head history](../results/heads_training_history.csv) and [four-layer history](../results/layers_training_history.csv).

## 7. Autoregressive text-generation experiments

The generation function retains the initial prompt, repeatedly samples from the next-character probability distribution and limits the input to the model's most recent 64 tokens. The unknown token is excluded from sampling. The initial generation check produced 250 additional characters; subsequent comparisons use 300 additional characters per sample.

### 7.1 Temperature comparison

The baseline model, prompt `Once upon a time`, seed 42 and generation length of 300 characters were held constant.

| Temperature | Observation from the recorded sample |
|---|---|
| 0.5 | Familiar vocabulary and repeated constructions, including `to to play`; sentence meaning remains weak. |
| 1.0 | Greater variation, recognisable words and malformed forms such as `coully`, `twought` and `explons`. |
| 1.5 | Irregular character combinations, unusual punctuation and noticeably lower readability in this sample. |

Lower temperatures concentrate probability on more likely characters; higher temperatures flatten the distribution. These samples illustrate a predictability–diversity trade-off but do not establish an optimal temperature across prompts and seeds.

Evidence: [complete temperature results](../results/baseline_temperature_results.csv).

### 7.2 Prompt comparison

| Prompt | Recorded result |
|---|---|
| Once upon a time | 300 new characters; recognisable story-opening structure but weak coherence. |
| One day, a little girl | 300 new characters; sentence-like fragments with spelling errors. |
| There was a little dog | 300 new characters; later continuation very similar to the second sample. |

All three samples used temperature 1.0 and seed 42. The similarity between the second and third continuations is directly visible in the exported text. The fixed seed, limited context and learned distributions may contribute to this observation; their individual effects were not separately tested.

The notebook also records identical outputs when a baseline generation test was repeated using the same settings and seed in the original runtime. This is a specific reproducibility check, not a guarantee across platforms.

Evidence: [complete prompt results](../results/baseline_prompt_results.csv).

### 7.3 Comparative generation across model configurations

All three models generated 300 additional characters with the prompt `Once upon a time`, temperature 1.0 and seed 42. Short excerpts below are preserved as generated; they are not manually corrected.

| Configuration | Original generated excerpt | Observation |
|---|---|---|
| A – Baseline | `A named and little went it to the coully and twought the felt.` | Recognisable sentence fragments with malformed words. |
| B – More Heads | `The sees, orroded find a sudde weredso it it the bluake.` | Repetition and irregular word formation. |
| C – More Layers | `Lily, cheret toll, seon. Everyore crallors.` | Dialogue-like patterns, but continued spelling and coherence limitations. |

Despite Experiment C's improved predictive metrics, the selected generated samples do not establish a clear improvement in overall narrative quality. The practical demonstrates why numerical evaluation should be combined with qualitative inspection. No formal human-rating study was conducted.

Evidence: [complete comparative generation results](../results/model_generation_comparison.csv).

## 8. Model persistence and restoration

The checkpoints contain the model state dictionary, architecture and training configurations, vocabulary and unknown-token identifier. The original runtime reconstructed all three architectures using strict state dictionary loading and compared predictions on the same validation batch.

| Experiment | Checkpoint size (bytes) | Restoration device | Maximum logit difference | Logits match | Predictions match |
|---|---:|---|---:|---|---|
| A – Baseline | 334,013 | cuda:0 | 0.0 | True | True |
| B – More Heads | 333,911 | cuda:0 | 0.0 | True | True |
| C – More Layers | 609,129 | cuda:0 | 0.0 | True | True |

The recorded restoration and equivalence tests passed for all three models without further training. This demonstrates equivalent inference for the selected batch within the tested environment. The checkpoints do not contain the complete optimiser and random generator states required for exact training continuation.

Evidence: [checkpoint verification](../results/model_checkpoint_verification.csv), [restoration verification](../results/model_restoration_verification.csv) and [prediction equivalence](../results/model_prediction_equivalence.csv).

**Recovery provenance:** After an apparent Colab runtime reset, the 17 original backed-up artefacts were restored. The three verification CSVs linked above were reconstructed from the original Section 11 screenshot evidence, not produced by newly executed restoration tests. The original notebook outputs remain the primary execution evidence for those tests. Matching values and file sizes do not independently establish byte-for-byte identity with the lost originals.

## 9. Limitations and interpretation

- Only the first 1,000 TinyStories training records were selected; their representativeness was not established.
- A story-level split prevents exact overlapping stories, but near-duplicates were not investigated. Joined corpora can also produce batches crossing story boundaries.
- The 64-character context, small vocabulary representation and limited training budget constrain long-form generation.
- One seed, fixed sampled validation batches and no independent final test set limit the strength of architectural conclusions.
- Qualitative observations are based on selected samples rather than formal ratings or systematic linguistic metrics.
- Execution times are specific to the recorded runtime. Peak GPU memory and inference latency were not measured as part of the comparison.
- Checkpoint verification covers the tested input batch and runtime, not complete portability or training reproducibility.

Future work could evaluate additional seeds, longer context windows, alternative tokenisation, larger datasets, independent test data and structured human evaluation. These are proposed investigations, not completed experiments.

## 10. Evidence inventory and conclusion

The final archive contains three model checkpoints, eleven experimental CSVs, six PNG graphs and one CSV inventory (21 files in total). The final archive procedure recorded successful existence, non-zero size, ZIP integrity and SHA-256 checks for the included artefacts. These checks establish consistency with the recovered files, not the scientific validity of the experiments or the original byte identity of the reconstructed CSVs.

See the [experimental file inventory](../results/experimental_file_inventory.csv), [architecture documentation](01_Transformer_Architecture.md) and [complete notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb) for the supporting evidence.

In the recorded experiments, increasing model depth improved next-character prediction at an increased computational cost, whereas increasing attention heads did not improve the measured validation loss. All three configurations learned character-level patterns and were successfully restored, but their generated stories remained linguistically limited. The results are best interpreted as evidence from a small educational Transformer experiment rather than a general ranking of Transformer architectures.
