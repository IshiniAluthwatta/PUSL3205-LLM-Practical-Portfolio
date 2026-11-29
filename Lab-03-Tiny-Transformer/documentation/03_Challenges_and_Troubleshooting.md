# Challenges and Troubleshooting

**Module:** PUSL3205 – Large Language Models and Generative AI
**Laboratory:** Lab 03 – Developing a Tiny Transformer Language Model
**Academic year:** 2026/2027

## 1. Scope and approach

This document records the technical difficulties, preventive checks and experimental limitations associated with the Tiny Transformer practical. It complements Sections 1–11, 13 and 16 of the [completed notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb).

An observed issue is distinguished from a potential risk that was addressed through validation. A successful preventive check does not imply that a corresponding failure occurred. Similarly, the language-generation limitations are findings from the experiment rather than software exceptions.

## 2. Observed issues and limitations

| ID | Classification | Issue or finding | Recorded outcome |
|---|---|---|---|
| CH-01 | Non-blocking warning | Hugging Face authentication warning during public dataset retrieval | Dataset loaded successfully |
| CH-02 | Resource consideration | Dataset preparation involved downloading underlying files despite selecting only 1,000 stories | Retrieval completed in approximately 24.09 seconds |
| CH-03 | Model limitation | Spelling, grammatical and narrative errors in generated text | Original outputs retained for evaluation |
| CH-04 | Experimental finding | Additional attention heads did not improve final validation loss | Results retained and interpreted without assuming a universal trend |
| CH-05 | Runtime failure | Temporary Colab backup directory no longer available during final validation | Backup restored; final archive checks passed |

### 2.1 Dataset retrieval and authentication (CH-01 and CH-02)

The notebook selected the first 1,000 training records from `roneneldan/TinyStories` using Hugging Face Datasets. An unauthenticated access warning appeared, but retrieval of the public dataset completed. No authentication-related failure prevented the experiment.

Selecting a small subset did not avoid downloading and preparing the underlying dataset files. This highlights the difference between the selected experimental dataset and the data transferred or cached by the library.

**Response:** Continue after confirming successful retrieval, inspect the selected stories and verify their quality. Streaming or more selective retrieval could be investigated in future work; neither was evaluated here.

**Evidence:** Notebook Section 3; [dataset loading screenshot](../screenshots/07_TinyStories_Dataset_Loading.png).

### 2.2 Generated text quality (CH-03)

The models learned character patterns, but the generated stories contained malformed words, repetition and weak narrative continuity. The baseline comparison sample included words such as `coully`, `twought` and `explons`.

The experiments at temperatures 0.5, 1.0 and 1.5 illustrate how sampling affects output variation. Lower temperature produced more predictable patterns, while the higher-temperature sample contained more irregular character combinations. None of the settings established consistently coherent story generation.

The model's 64-character context, small training subset, character-level representation and limited optimisation budget are plausible contributors. Their separate effects were not isolated experimentally.

**Response:** Preserve the original generated outputs without correction, compare them alongside validation loss and perplexity, and identify future improvements rather than claiming that the issue was resolved.

**Evidence:** Notebook Sections 9, 10.7 and 12; [temperature samples](../results/baseline_temperature_results.csv), [comparative generation samples](../results/model_generation_comparison.csv).

### 2.3 Architectural comparison (CH-04)

The four-head model retained an embedding dimension of 64, reducing the dimensions per head from 32 to 16. Its parameter count remained unchanged, and its final validation loss was slightly higher than the baseline.

| Model | Heads | Layers | Parameters | Final validation loss | Final perplexity |
|---|---:|---:|---:|---:|---:|
| A – Baseline | 2 | 2 | 80,844 | 1.5533 | 4.7271 |
| B – More Heads | 4 | 2 | 80,844 | 1.5631 | 4.7736 |
| C – More Layers | 2 | 4 | 147,788 | 1.4476 | 4.2531 |

The deeper model achieved the best predictive measurements but required more parameters and training time. Reduced dimensions per attention head are one possible explanation for Model B's result, not an established cause. Individual attention-head behaviour was not measured.

**Response:** Retain all three outcomes and compare them under the same evaluation procedure. Repeat with multiple seeds and consider equal-compute comparisons in future experiments.

**Evidence:** Notebook Section 10; [configuration comparison](../results/model_configuration_comparison.csv).

## 3. Runtime storage incident and recovery (CH-05)

### 3.1 Symptom and diagnosis

During Section 16.2, the following assertion failed because the expected temporary directory was unavailable:

```python
backup_dir = Path("/content/lab03_backup")
assert backup_dir.is_dir(), "Experimental backup directory is missing."
```

The recorded error was `AssertionError: Experimental backup directory is missing.` The execution counter had restarted, suggesting a new Colab runtime. The precise reason for the session reset was not independently confirmed.

Colab runtime storage is temporary. The missing directory was a storage availability issue, not evidence that the trained model weights had become invalid or that the training procedure had failed.

### 3.2 Recovery and provenance

The earlier downloaded backup contained 17 original artefacts: three model checkpoints, eight CSV result files and six PNG graphs. These were preserved. The three verification CSV files created in Section 11.5 after the initial backup were no longer available in that runtime.

Those three CSVs were reconstructed from the recorded Section 11 screenshots. They represent the original observed checkpoint, restoration and prediction-equivalence results; they are not outputs from newly executed restoration tests. Their recorded values and file sizes matched the screenshot evidence, but their byte-for-byte identity with the lost originals cannot be established.

A recovery ZIP was uploaded and extracted into `/content/lab03_backup`. Section 16.2 was then rerun, followed by archive creation and download. The original training experiments were not repeated.

### 3.3 Final verification

| Check | Recorded outcome |
|---|---|
| Original artefacts recovered | 17 |
| Verification CSVs reconstructed | 3 |
| Expected experimental files | 20 |
| File existence and non-zero size checks passed | 20 |
| Failed file checks | 0 |
| Additional inventory file | 1 |
| Total files in final ZIP | 21 |
| ZIP integrity | Pass |
| Archive file inventory | Pass |
| SHA-256 comparison | Pass |
| Final archive | `Lab_03_Final_Experimental_Results.zip` |

The final archive checks establish that the packaged bytes match the files used to construct the archive. They do not independently reproduce the experiments, validate the scientific conclusions or prove that reconstructed CSVs are byte-identical to the lost originals.

**Evidence:** Notebook Sections 11.2–11.5, 13.15 and 16.2–16.5; [file inventory](../results/experimental_file_inventory.csv); [final validation](../screenshots/57_Final_Experimental_Artefact_Validation.png); [archive validation](../screenshots/58_Final_Archive_Creation_and_Validation.png).

### 3.4 Prevention and recovery guidance

- Download checkpoints and results immediately after each major experimental stage.
- Retain the notebook with its original cell outputs and maintain copies outside the temporary runtime.
- Update the backup whenever additional CSV files or plots are exported.
- Record checksums and distinguish recovered or reconstructed data from original exports.
- Before final validation, confirm that the backup directory exists. If a fresh runtime is used, restore a trusted local backup first rather than unnecessarily retraining the models.

For future recovery, a previously downloaded, trusted archive can be inspected and extracted to the expected location. The final organised archive uses `models/` and `results/` directories, whereas the earlier recovery archive uses `lab03_backup/`; these layouts should not be treated as interchangeable without adjusting the extraction procedure. When reproducing the experiment from the beginning, the standard notebook export cells recreate the working directory.

## 4. Preventive verification and technical risks

| Area | Potential risk | Check or mitigation | Observed result |
|---|---|---|---|
| Execution environment | CUDA or dependency incompatibility | Import checks and GPU matrix multiplication | Required libraries imported; GPU calculation verified |
| Dataset quality | Missing, empty or duplicated records | Inspect selected stories and check exact duplicates | Zero missing, empty or exact duplicate stories |
| Data leakage | Training and validation share stories or vocabulary information | Story-level 900/100 split and training-only vocabulary | Zero exact overlapping stories |
| Tokenisation | Unknown characters or incorrect mappings | Unknown token and encode/decode check | 76 vocabulary entries; zero unknown corpus tokens |
| Sequence preparation | Incorrect next-character alignment | Compare shifted input and target sequences | Alignment check passed |
| Tensor compatibility | Incorrect shape, dtype or device | Inspect input, target and logits | Inputs and targets `(32, 64)`; logits `(32, 64, 76)` |
| Causal attention | Access to future tokens | Triangular mask and functional prefix test | Maximum prefix-logit difference 0.0 in the tested sequence |
| Optimisation | Non-finite losses | Initial loss check and training loss guard | All three runs completed |
| Evaluation | Inconsistent samples across configurations | Fixed evaluation generators | Common evaluation procedure used |
| Inference sampling | Unsupported prompts or invalid temperature | Input validation and unknown-token suppression | Valid generation samples recorded |
| Reproducibility | Variation between repeated generation runs | Fixed generation seed | Identical outputs for the repeated test |
| Model restoration | Incompatible weights or architecture | Strict state dictionary loading and inference comparison | All three models restored; maximum logit difference 0.0 |

These checks support the implementation's reliability within the recorded environment. They are not exhaustive tests, and no GPU out-of-memory error or dependency failure was recorded.

### 4.1 Environment and resource constraints

The main experiments used a Tesla T4 GPU with approximately 14.56 GiB of reported GPU memory. Batch size 32, context length 64 and embedding dimension 64 kept the experiment manageable. The full numerical corpora were retained on the CPU and sampled batches transferred to the selected device.

A larger context window would increase full self-attention's quadratic sequence-length cost. Larger models could also require greater activation and parameter memory. Peak GPU memory was not measured, so the experiment does not provide a quantified memory comparison.

### 4.2 Data quality and tokenisation

The training-only vocabulary comprises 75 observed characters and one unknown token. Building it after the story split avoids directly using validation characters to determine the model's vocabulary. The absence of exact duplicate stories does not establish the absence of near-duplicates.

Because stories were joined with newline separators, some sampled windows may cross story boundaries. A future story-aware sampling strategy could investigate the impact of this behaviour.

### 4.3 Numerical and causal validation

The initial baseline batch loss was 4.4828, compared with a uniform-distribution reference of approximately 4.3307 for 76 vocabulary entries. A randomly initialised model is not required to produce uniform probabilities, so the difference is not itself an error.

The attention mask contained 2,016 blocked future-token positions and 2,080 permitted positions. Modifying the latter half of a sequence left the prefix logits unchanged in the recorded causality test. This supports the intended masking behaviour for the tested input.

The training loop checks finite loss before backpropagation. Epoch 0's missing mean training-update loss is intentional because no updates had yet occurred. Training-evaluation and validation losses are recorded separately from the average loss during parameter updates.

### 4.4 Reproducibility and checkpoint compatibility

The notebook uses seed 42 and separate seeded generators for training, evaluation and generation. Repeated generation with the same settings returned identical text in the recorded test. This does not guarantee reproducibility across different devices or library versions.

The checkpoint includes the state dictionary, architecture configuration, training configuration, vocabulary and unknown-token identifier. All three models were reconstructed using strict loading and compared with their original models on the same validation batch. The verification used absolute tolerance `1e-5` and relative tolerance `1e-4`; the measured maximum logit difference was 0.0 for all three.

The checkpoints support inference restoration, not exact continuation of training, because they do not include optimizer and complete random-generator state. A fresh inference session must also have the corresponding model class and tokenizer mapping available.

## 5. Remaining limitations and recommended investigations

| Limitation | Proposed investigation |
|---|---|
| Small first-1,000-story subset | Use a larger or more representative subset |
| Fixed 64-character context | Compare longer context windows and measure resource costs |
| Character-level representation | Compare with subword tokenisation |
| Single training seed | Repeat each architecture across multiple seeds |
| Fixed sampled validation batches | Expand validation coverage and introduce an independent test set |
| Limited qualitative samples | Apply structured human evaluation across more prompts and seeds |
| Different computational cost between architectures | Compare under matched computational budgets |
| Temporary runtime storage | Download updated artefact backups after each major experiment |
| Inference-only checkpoints | Save optimizer and random-generator states if exact training continuation is required |

These proposals are future work, not completed experiments. No additional performance claims are made for them.

## 6. Learning and Reflection

### 6.1 Understanding Technical Challenges

One of the more challenging concepts in this practical was
understanding how causal attention supports autoregressive
language modelling.

The relationship between input sequences, target sequences
and attention masking requires careful consideration because
the model must learn to predict subsequent characters without
accessing future information.

The functional causality experiment provided a practical
demonstration of this concept. When the final 32 tokens of
the input sequence were modified, the output logits for the
unchanged earlier positions remained identical.

This result helped illustrate the importance of causal
masking in maintaining the correct next-character prediction
objective.

### 6.2 Understanding Model Performance

An important observation from this practical was that
successful code execution does not necessarily indicate
successful language generation.

Although all three Transformer models completed training
successfully and achieved substantial reductions in
validation loss and perplexity, the generated text continued
to contain spelling errors, incomplete sentences and weak
narrative coherence.

Experiment C achieved the lowest validation loss of 1.4476
and perplexity of 4.2531. However, these improvements did
not guarantee that the generated stories were grammatically
correct or meaningful.

This demonstrates the importance of combining quantitative
performance measurements with qualitative evaluation.

### 6.3 Learning from the Runtime Storage Issue

The Google Colab runtime storage incident demonstrated
the importance of maintaining reliable experimental backups.

The temporary backup directory became unavailable during
the final artefact validation process, resulting in an
AssertionError.

Fortunately, the previously downloaded backup contained
17 original experimental artefacts, including the trained
model checkpoints, training histories and evaluation results.

Three additional verification CSV files were reconstructed
using the previously captured experimental screenshots.

These reconstructed files represent earlier observed
verification results rather than newly executed experiments.

The recovery procedure avoided unnecessary model retraining
and preserved the original experimental measurements.

This experience highlights the importance of regular backups,
file integrity verification and transparent documentation
of recovery procedures.

### 6.4 Systematic Testing and Verification

The practical demonstrated the value of incorporating
verification procedures throughout machine learning
development.

Dataset quality checks, vocabulary validation, tensor
dimension checks, causal attention testing and model
restoration verification provided evidence of technical
correctness at different implementation stages.

All three restored models produced identical logits and
next-character predictions for the selected validation
inputs.

However, successful verification of these technical properties
does not establish that the models can generate reliable
or coherent language under all conditions.

This distinction is important when evaluating machine
learning systems for practical applications.

### 6.5 Individual Contribution and Understanding

My individual contribution to this practical included reviewing
the Transformer architecture, examining the dataset preparation
and tokenisation procedures, analysing the training and
validation results, and comparing the performance of the
three model configurations.

I also reviewed the generated text samples, causal attention
verification, model restoration results and experimental
limitations to develop my understanding of Transformer-based
language modelling.

Through these activities, I developed a better understanding
of the relationship between model architecture, predictive
performance, computational efficiency and text-generation
quality.

AI-assisted guidance and external technical support were
received during implementation, troubleshooting and
documentation preparation.

### 6.6 Overall Learning Reflection

The practical demonstrates that machine learning development
involves more than implementing a neural network and
achieving lower prediction errors.

Reliable development also requires careful dataset
preparation, controlled experimentation, systematic testing,
critical interpretation and effective management of
experimental artefacts.

If this practical were repeated, I would consider introducing
more frequent backups, additional random-seed experiments,
longer context windows and structured evaluation of generated
text quality.

These improvements could provide stronger evidence of
model reliability, generalisation and language-generation
performance.

Overall, the practical provides a valuable foundation
for understanding Transformer architectures, experimental
evaluation, troubleshooting and responsible machine
learning development.

## 7. Supporting evidence and acknowledgement

- [Completed notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb)
- [Transformer architecture](01_Transformer_Architecture.md)
- [Experimental results](02_Experimental_Results.md)
- [Checkpoint verification](../results/model_checkpoint_verification.csv)
- [Restoration verification](../results/model_restoration_verification.csv)
- [Prediction equivalence](../results/model_prediction_equivalence.csv)
- [File inventory and checksums](../results/experimental_file_inventory.csv)
- [Functional causality evidence](../screenshots/25_Functional_Causality_Test.png)
- [Reference implementation](../reference/tiny_transformer_llm.py)

The lecturer-provided materials are the foundation for the activity.
