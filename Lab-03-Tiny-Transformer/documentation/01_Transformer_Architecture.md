# Transformer Architecture

**Module:** PUSL3205 – Large Language Models and Generative AI
**Laboratory:** Lab 03 – Developing a Tiny Transformer Language Model
**Academic year:** 2026/2027

## 1. Purpose and implementation scope

The practical investigates a small autoregressive language model trained from randomly initialised parameters on a subset of TinyStories. The objective is to predict the next character, examine the effect of attention-head count and Transformer depth, and preserve the trained model for future inference. This is an educational implementation rather than a production-scale LLM.

The lecturer's [introductory exercise](../reference/transformer_practice.py) demonstrates explicit multi-head attention, residual connections, normalisation and a feed-forward network using repeated short sentences. The [main reference implementation](../reference/tiny_transformer_llm.py) uses PyTorch Transformer encoder-layer components with causal masking. The [experimental notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb) extends this approach with configurable architectural settings, training-only vocabulary construction, consistent evaluation, functional verification and checkpoint restoration.

## 2. Data representation and next-character prediction

The first 1,000 stories from `roneneldan/TinyStories` were selected and split at story level with seed 42 before constructing the corpora. Stories were joined with newline separators while retaining capitalisation, punctuation and whitespace.

| Property | Recorded value |
|---|---:|
| Training stories | 900 |
| Validation stories | 100 |
| Exact overlapping stories | 0 |
| Training character tokens | 844,154 |
| Validation character tokens | 98,484 |
| Unique training characters | 75 |
| Vocabulary size | 76 |
| Unknown token ID | 75 |
| Unknown corpus tokens | 0 in both subsets |

The `stoi` and `itos` dictionaries map characters to integers and back. The vocabulary is constructed from training text only; an additional `<UNK>` token handles characters outside that vocabulary. The generation function rejects prompts containing unknown characters and excludes the unknown token from sampling.

A batch is constructed by sampling starting positions from the selected corpus. Targets are shifted by one character relative to inputs. For example, `Hell` corresponds to `ello`. This is a self-supervised objective: the text itself supplies the prediction targets. Because the corpus joins stories with newlines, some sampled windows can cross story boundaries.

## 3. Model architecture and data flow

The `TinyTransformer` class combines learned token embeddings, learned positional embeddings, a stack of masked Transformer layers and a linear language modelling head. Although the implementation uses `nn.TransformerEncoderLayer` and `nn.TransformerEncoder`, causal masking makes its behaviour autoregressive and decoder-style. It does not contain a separate encoder-decoder cross-attention mechanism.

```text
Character IDs                         [32, 64]
       |
       v
Token embedding + positional embedding [32, 64, 64]
       |
       v
Causally masked Transformer stack      [32, 64, 64]
       |
       v
Linear language modelling head         [32, 64, 76]
       |
       +--> Cross-entropy against shifted targets (training)
       |
       +--> Last-position logits and sampling (generation)
```

The dimensions above refer to a full training batch, with 32 sequences, 64 character positions and 76 possible output token identifiers.

### 3.1 Token and positional embeddings

The token embedding matrix has shape 76 × 64. Each character identifier indexes a learned 64-dimensional vector. The positional embedding matrix has shape 64 × 64, providing a learned vector for each available context position. Adding these representations allows the attention layers to process character identity together with positional information.

### 3.2 Masked multi-head self-attention

Self-attention combines information across sequence positions using query, key and value projections. The scaled dot-product attention operation conceptually applies softmax to the scaled query-key scores plus an additive mask, then multiplies by the value matrix:

`Attention(Q, K, V) = softmax(QK^T / sqrt(d_k) + M)V`

Here `d_k` is the per-head key dimension. The conceptual additive mask assigns negative infinity to prohibited future positions. The actual PyTorch implementation supplies a Boolean upper-triangular mask, where `True` denotes a blocked position. The mask permits each position to attend to itself and earlier characters, preventing access to future prediction targets.

At context length 64, the recorded mask contains 2,016 blocked positions and 2,080 allowed positions. Multiple attention heads divide the fixed embedding dimension into parallel representations. The baseline has two heads of 32 dimensions each; the four-head variant has four heads of 16 dimensions each.

### 3.3 Feed-forward network, residual connections and normalisation

Each PyTorch Transformer encoder layer contains multi-head attention and a position-wise feed-forward network with linear transformations from 64 to 128 dimensions and back to 64, using GELU activation. Residual connections retain information from the input of each sublayer. Layer normalisation helps regulate the representations passed between transformations. The implementation uses the default post-normalisation ordering of `TransformerEncoderLayer` and sets dropout to zero for all three configurations.

### 3.4 Language modelling head

The output projection maps each 64-dimensional hidden representation to 76 logits. These are unnormalised scores, not probabilities. Cross-entropy consumes the raw logits during training. During generation, the last position's logits are divided by a positive temperature, the unknown token is masked, and softmax converts the scores into probabilities for sampling.

## 4. Experimental architecture configurations

| Configuration | A – Baseline | B – More Heads | C – More Layers |
|---|---:|---:|---:|
| Vocabulary size | 76 | 76 | 76 |
| Context length | 64 | 64 | 64 |
| Embedding dimension | 64 | 64 | 64 |
| Attention heads | 2 | 4 | 2 |
| Dimensions per head | 32 | 16 | 32 |
| Transformer layers | 2 | 2 | 4 |
| Feed-forward dimension | 128 | 128 | 128 |
| Dropout | 0.0 | 0.0 | 0.0 |
| Trainable parameters | 80,844 | 80,844 | 147,788 |

Changing the head count at a fixed embedding dimension changes how projected features are partitioned without changing the parameter count of this implementation. Adding two layers increases the parameter count by 66,944. The deeper configuration requires more operations per training iteration.

## 5. Training and evaluation interface

All three configurations use AdamW, a learning rate of 0.001, weight decay of 0.01, cross-entropy loss, batch size 32 and 15 defined epochs of 100 sampled updates. Each model receives 1,500 optimisation steps. An epoch is a fixed number of randomly sampled batches, not one exhaustive pass through the dataset.

For evaluation, the notebook uses 20 sampled batches from each split with fixed evaluation generator seeds. Cross-entropy is averaged across batches, and character-level perplexity is computed as `exp(validation_loss)`. The common dataset, vocabulary and evaluation procedure support a controlled comparison, although equal iteration counts do not imply equal computational cost.

| Architecture | Final validation loss | Final validation perplexity |
|---|---:|---:|
| A – Baseline | 1.5533 | 4.7271 |
| B – More Heads | 1.5631 | 4.7736 |
| C – More Layers | 1.4476 | 4.2531 |

The saved results favour the deeper model for next-character prediction in this run. They do not establish that increasing depth always improves performance, or that the deeper model produces more coherent stories. See the [comparison CSV](../results/model_configuration_comparison.csv) for recorded measurements.

## 6. Architecture verification evidence

| Verification | Recorded outcome |
|---|---|
| Training and validation input shapes | 32 × 64 |
| Training and validation target shapes | 32 × 64 |
| Next-character target alignment | True for both sampled batches |
| Input and target data type | `torch.int64` |
| Forward-pass output shape | 32 × 64 × 76 |
| Forward-pass output data type | `torch.float32` |
| Forward-pass device | `cuda:0` |
| All output logits finite | True |
| Functional causal-mask test | Pass |
| Maximum unchanged-prefix logit difference | 0.0 |
| Initial single-batch cross-entropy | 4.4828 |
| Uniform prediction reference loss | 4.3307 |

The functional causality test modified the last 32 tokens while preserving the first 32. Earlier logits remained unchanged in the tested example. This provides evidence against future-token leakage in that test, not exhaustive proof for every possible input. The initial loss of 4.4828 refers to one batch before optimisation, whereas the epoch-zero validation loss is calculated using the evaluation procedure.

## 7. Autoregressive generation and persistence

The generation function retains the supplied prompt and repeatedly predicts and samples a new character using the latest available context of at most 64 tokens. It uses a device-compatible seeded random generator and evaluation mode without gradient calculations. Its limited context, character-level tokenisation and model capacity restrict long-range narrative coherence.

Each checkpoint contains the trained state dictionary, architecture configuration, training configuration, vocabulary and unknown token ID. The three architectures were reconstructed and loaded using strict state dictionary validation. The original and restored models produced matching logits and identical predicted identifiers for the selected validation batch, with maximum logit difference 0.0 for all three models. The checkpoints support inference restoration, not exact training continuation, because optimiser and random generator states were not saved.

## 8. Limitations and further investigation

The small dataset subset, fixed 64-character context, single experimental seed and sampled validation batches limit generalisation claims. The model has no independent final test dataset and its text-generation quality was assessed through a small number of examples. Further work could compare longer context windows, subword tokenisation, larger datasets, multiple seeds and additional model configurations. Such changes were not evaluated in the recorded practical.

## 9. Evidence and acknowledgement

- [Experimental notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb), Sections 4–11 and 12–15.
- [Lecturer's introductory reference script](../reference/transformer_practice.py).
- [Lecturer's main reference script](../reference/tiny_transformer_llm.py).
- [Model configuration comparison](../results/model_configuration_comparison.csv).
- [Model prediction equivalence](../results/model_prediction_equivalence.csv).
- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- Eldan and Li (2023), *TinyStories: How Small Can Language Models Be and Still Speak Coherent English?*: https://arxiv.org/abs/2305.07759
- PyTorch documentation: https://docs.pytorch.org/

This architecture summary is based on the lecturer-provided materials and recorded notebook implementation and outputs.
