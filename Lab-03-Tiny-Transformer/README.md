# Lab 03 – Developing a Tiny Transformer Language Model

**Module:** PUSL3205 – Large Language Models and Generative AI
**Student:** Ishini Aluthwatta
**Academic year:** 2026/2027
**Tools:** Google Colab, Python, PyTorch, Hugging Face Datasets

## 1. Objective

This laboratory investigates how a small autoregressive Transformer learns to predict characters and generate text. The practical covers data exploration, character-level tokenisation, causal self-attention, model training, evaluation, architectural comparison and model persistence using the TinyStories dataset.

The objective is to understand the development and evaluation process rather than to produce a production-ready language model.

**Main practical evidence:** [Completed Jupyter notebook](notebooks/Lab_03_Tiny_Transformer.ipynb).

## 2. Tasks and implementation

The following table maps the eleven required laboratory tasks to the recorded notebook sections.

| Lab sheet task | Implementation and evidence | Notebook section |
|---|---|---|
| Load and explore the dataset | Selected 1,000 TinyStories records; displayed examples and analysed story lengths | 3 |
| Preprocess the text | Story-level split, training-only character vocabulary, encoding and decoding | 4 |
| Prepare training data | Random batches with targets shifted by one character | 5 |
| Build the Transformer | Token and positional embeddings, causal multi-head attention, feed-forward layers, residual connections and layer normalisation | 6 |
| Initialise the model | Architecture, initial loss verification, AdamW and cross-entropy configuration | 6–7 |
| Train the model | 15 defined epochs of 100 optimisation steps per model | 7, 10 |
| Monitor training | Training and validation histories and learning curves | 8, 10 |
| Evaluate the model | Validation cross-entropy and character-level perplexity | 8, 10 |
| Generate stories | Autoregressive generation from prompts and temperature comparisons | 9, 10 |
| Experiment with model settings | Compared attention-head count and Transformer depth | 10 |
| Save the trained model | Three checkpoints; strict restoration and prediction equivalence checks | 11, 16 |

The optional Gradio chat interface was not implemented. Sections 12–15 provide critical discussion, troubleshooting, learning outcomes and future improvements, including mechanisms that could improve model performance.

## 3. Environment and experimental configuration

| Item | Recorded setting |
|---|---|
| Execution environment | Google Colab, Linux |
| Python | 3.13.16 |
| PyTorch | 2.14.1+cu130 |
| Hugging Face Datasets | 4.8.5 |
| NumPy / Pandas / Matplotlib | 2.4.6 / 2.2.3 / 3.10.0 |
| GPU | NVIDIA Tesla T4; approximately 14.56 GiB reported memory |
| Dataset | `roneneldan/TinyStories`, `train[:1000]` |
| Training / validation | 900 / 100 stories |
| Vocabulary | 76 tokens: 75 training characters and one unknown token |
| Context length / batch size | 64 characters / 32 sequences |
| Embedding / feed-forward dimensions | 64 / 128 |
| Activation / dropout | GELU / 0.0 |
| Optimiser | AdamW, learning rate 0.001, weight decay 0.01 |
| Loss | Cross-entropy |
| Training budget | 15 epochs × 100 sampled updates = 1,500 updates per model |
| Evaluation | 20 consistently sampled batches per split per evaluation |
| Main random seed | 42 |

Here an epoch is a fixed number of randomly sampled updates, not a complete pass through the corpus. Evaluation measures are estimates from sampled batches, not an exhaustive independent test.

### Architecture overview

```text
Input character IDs (B × T)
          |
Token embeddings + learned positional embeddings
          |
Stacked Transformer blocks
  - masked multi-head self-attention
  - residual connections and layer normalisation
  - position-wise feed-forward network (GELU)
          |
Linear language modelling head
          |
Next-character logits (B × T × 76)
```

The implementation uses PyTorch `TransformerEncoderLayer` blocks with causal masking to perform decoder-style autoregressive language modelling. There is no separate encoder-decoder cross-attention architecture. The functional causality test produced a maximum earlier-logit difference of 0.0 after modifying future tokens in the selected input.

See [Transformer architecture](documentation/01_Transformer_Architecture.md) for the implementation details and theoretical discussion.

## 4. Results and evidence

### 4.1 Comparative model performance

| Metric | A – Baseline | B – More Heads | C – More Layers |
|---|---:|---:|---:|
| Attention heads | 2 | 4 | 2 |
| Transformer layers | 2 | 2 | 4 |
| Trainable parameters | 80,844 | 80,844 | 147,788 |
| Initial validation loss | 4.4964 | 4.4970 | 4.4211 |
| Final training evaluation loss | 1.5545 | 1.5750 | 1.4487 |
| Final validation loss | 1.5533 | 1.5631 | **1.4476** |
| Final validation perplexity | 4.7271 | 4.7736 | **4.2531** |
| Final generalisation gap (validation minus training evaluation loss) | -0.0012 | -0.0119 | -0.0010 |
| Best observed epoch | 15 | 15 | 15 |
| Training and evaluation duration (seconds) | 12.0665 | 12.4938 | 19.6629 |

Experiment C achieved the lowest measured validation loss and perplexity, but required more parameters and computation. Increasing the number of heads alone did not improve the final validation loss in this run. At a fixed embedding dimension, four heads allocate 16 dimensions per head rather than 32. Whether this explains the performance difference remains a hypothesis; attention-head behaviour was not directly analysed.

The baseline validation loss fell from 4.4964 to 1.5533. The small final generalisation gaps do not indicate substantial overfitting in the observed measurements, but do not establish generalisation to an independent test set.

[Full configuration comparison (CSV)](results/model_configuration_comparison.csv) · [Baseline summary (CSV)](results/baseline_performance_summary.csv)

### 4.2 Learning curves

![Baseline training and validation learning curves](results/baseline_learning_curves.png)

![Comparative validation loss](results/model_comparison_validation_loss.png)

![Comparative validation perplexity](results/model_comparison_perplexity.png)

Additional visualisations: [baseline perplexity](results/baseline_validation_perplexity.png), [baseline generalisation gap](results/baseline_generalisation_gap.png), [comparative training loss](results/model_comparison_training_loss.png).

Training histories: [Experiment A](results/baseline_training_history.csv), [Experiment B](results/heads_training_history.csv), [Experiment C](results/layers_training_history.csv). Epoch 0 represents evaluation before training; its batch-training loss is intentionally undefined.

### 4.3 Text generation

Generation experiments used story-opening prompts, including `Once upon a time`, and temperature values of 0.5, 1.0 and 1.5. Lower-temperature generation tended towards familiar and repetitive patterns, while higher-temperature generation showed greater variation and more irregular character combinations in the recorded samples.

All models produced some recognisable words and punctuation, but spelling, grammatical structure and narrative coherence remained limited. The improved numerical performance of Experiment C did not demonstrate a corresponding clear improvement in overall story quality. The original generated text is preserved without manual correction.

- [Temperature comparison](results/baseline_temperature_results.csv)
- [Multiple-prompt generation](results/baseline_prompt_results.csv)
- [Comparative model generation](results/model_generation_comparison.csv)

### 4.4 Checkpoint restoration

All three trained models were reconstructed using saved configurations and strict parameter loading. On the selected validation batch, the maximum logit difference between each original and restored model was 0.0, with identical predicted token identifiers. No additional training was performed in these restoration tests.

The checkpoints include model parameters, architecture and training configurations, vocabulary and unknown-token identifier. They support inference restoration but not exact continuation of training because optimiser and random generator states were not saved.

Verification records: [checkpoint validation](results/model_checkpoint_verification.csv), [restoration](results/model_restoration_verification.csv), [prediction equivalence](results/model_prediction_equivalence.csv).

**Provenance:** These three verification CSVs were reconstructed from the saved Section 11 screenshots after a Colab runtime storage incident. They reflect the previously executed tests, not newly executed tests. The original 17 experimental artefacts were recovered from the earlier downloaded backup. The recovered CSVs cannot be confirmed as byte-identical to the lost originals.

The [experimental file inventory](results/experimental_file_inventory.csv) records SHA-256 hashes of the 20 recovered experimental files. The final ZIP contained 21 files including this inventory. The checksums establish integrity of the recovered package, not independent scientific validity.

## 5. Observations, challenges and improvements

| Observation or challenge | Interpretation and response |
|---|---|
| Public dataset authentication warning | Non-blocking; dataset retrieval succeeded |
| Potential information leakage | Story-level separation and training-only vocabulary; no exact overlap observed |
| Future-token leakage risk | Causal mask and functional prefix-logit verification |
| Limited generation quality | Small corpus, model capacity, context and training budget constrain language learning |
| Architectural trade-off | Deeper model improved measured prediction but increased computational cost |
| Colab temporary storage loss | Earlier backup restored; three verification CSVs reconstructed transparently |
| Limited generalisation evidence | One seed, sampled validation and no independent test set |

Potential improvements include larger datasets, longer contexts, subword tokenisation, learning-rate scheduling, regularisation, additional seeds and a separate final test set. Structured evaluation of spelling, grammar and coherence would complement perplexity. These are proposed investigations, not completed experiments or guaranteed improvements.

See [Challenges and troubleshooting](documentation/03_Challenges_and_Troubleshooting.md) and [Experimental results](documentation/02_Experimental_Results.md) for the detailed analysis.

## 6. Learning outcomes

The recorded activities provide evidence for studying the following competencies:

- Character-level tokenisation and self-supervised next-character prediction.
- Token embeddings, positional embeddings, masked attention and Transformer depth.
- PyTorch model implementation, optimisation and numerical validation.
- Loss curves, perplexity and the distinction between predictive and linguistic quality.
- Controlled architectural comparison and computational trade-offs.
- Seeded generation, checkpoint restoration and evidence preservation.
- Critical interpretation of experimental limitations and responsible AI-assisted development.

The [observations and learning outcomes](documentation/04_Observations_and_Learning_Outcomes.md) document includes the individual reflection.

## 7. Portfolio navigation

| Resource | Purpose |
|---|---|
| [Notebook](notebooks/Lab_03_Tiny_Transformer.ipynb) | Full implementation, saved outputs, discussion and references |
| [01 – Transformer architecture](documentation/01_Transformer_Architecture.md) | Model structure, theory and data flow |
| [02 – Experimental results](documentation/02_Experimental_Results.md) | Quantitative and qualitative evidence |
| [03 – Challenges and troubleshooting](documentation/03_Challenges_and_Troubleshooting.md) | Observed issues, checks and recovery |
| [04 – Observations and learning outcomes](documentation/04_Observations_and_Learning_Outcomes.md) | Learning, interpretation and individual reflection |
| [Results](results/) | CSV records, plots and checksum inventory |
| [Screenshots](screenshots/) | Supporting execution evidence |

The planned local evidence structure also includes `models/` for three checkpoints (`baseline_model.pt`, `heads_model.pt`, `layers_model.pt`) and `reference/` for the lecturer-provided `transformer_practice.py` and `tiny_transformer_llm.py`. If repository ignore rules or distribution restrictions exclude these files, retain them in permitted storage and arrange lecturer access where required. Do not commit credentials or duplicate backup archives.

## 8. Reproduction instructions

1. Open `notebooks/Lab_03_Tiny_Transformer.ipynb` in Google Colab.
2. Select a GPU runtime if available. CPU execution may be considerably slower.
3. Ensure Python, PyTorch, Datasets, NumPy, Pandas and Matplotlib are available in compatible versions. If `datasets` is missing, run `%pip install datasets` in a setup cell before the notebook imports. The versions recorded in Section 3 are the observed environment, not a tested portable lockfile.
4. Obtain the lecturer-provided `transformer_practice.py` and upload it to `/content/transformer_practice.py` before executing Section 2. The main TinyStories model is defined inside the notebook; the other reference file is supporting material.
5. Ensure network access to the public TinyStories dataset. Execute the notebook sequentially in a new runtime if a fresh experiment is needed. Save new outputs separately from the original evidence.
6. Run the validation and export cells at the end, and download the resulting archive before disconnecting the runtime.

For reviewing the recorded work, running all cells again is unnecessary. The notebook contains saved experimental evidence. A new run may differ because of software versions, hardware, dataset availability and nondeterministic operations.

If only inference is needed, the checkpoints can be loaded with `torch.load(..., map_location='cpu', weights_only=True)` for trusted files, the saved architecture reconstructed using `TinyTransformer(**checkpoint['model_config'])`, and its state dictionary loaded strictly. The vocabulary and unknown-token ID must be reconstructed from the same checkpoint before using the generation function. See Section 11 for the tested restoration procedure.

## 9. References and acknowledgement

- PUSL3205 laboratory sheet 3 and lecturer-provided reference implementations (`transformer_practice.py`, `tiny_transformer_llm.py`).
- Vaswani, A. et al. (2017). *Attention Is All You Need*. https://arxiv.org/abs/1706.03762
- Eldan, R. and Li, Y. (2023). *TinyStories: How Small Can Language Models Be and Still Speak Coherent English?* https://arxiv.org/abs/2305.07759
- Loshchilov, I. and Hutter, F. (2019). *Decoupled Weight Decay Regularization*. https://arxiv.org/abs/1711.05101
- [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories)
- [PyTorch documentation](https://docs.pytorch.org/)
- [Hugging Face Datasets documentation](https://huggingface.co/docs/datasets/)
