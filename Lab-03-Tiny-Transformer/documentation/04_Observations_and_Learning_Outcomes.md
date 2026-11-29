# Observations and Learning Outcomes

**Module:** PUSL3205 – Large Language Models and Generative AI
**Laboratory:** Lab 03 – Developing a Tiny Transformer Language Model
**Academic year:** 2026/2027

## 1. Scope and evidence

This document summarises what the recorded practical demonstrates about small autoregressive Transformer models. It connects observations from the implementation and experiments with the underlying theory, practical skills and opportunities for further learning. It complements Sections 12–15 of the [completed notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb).

The observations describe the recorded experiments rather than independently verified student competencies. The student must confirm their own contribution, understanding and personal reflection before assessment submission.

## 2. Observations from the practical

| Activity | Recorded observation | Significance |
|---|---|---|
| Environment preparation | CUDA computation succeeded on the Tesla T4 GPU | Device availability and numerical correctness can be checked before training |
| Introductory reference exercise | Loss decreased from 3.1343 at step 0 to 0.0859 at step 900 | A small model can learn patterns in repeated text; this does not establish generalisation |
| Dataset exploration | 1,000 stories; no missing, empty or exact duplicate stories | Data quality should be assessed before tokenisation |
| Dataset separation | 900 training and 100 validation stories; zero exact overlap | Story-level separation reduces direct leakage |
| Tokenisation | 75 training characters and one unknown token | A vocabulary must be available for both training and inference |
| Batch preparation | Inputs and targets shaped 32 × 64 with verified one-character shift | Training examples can be created from raw text without manual labelling |
| Model forward pass | Logits shaped 32 × 64 × 76 | Each sequence position has a score for every vocabulary token |
| Causal attention | Maximum prefix-logit difference of 0.0 when future input tokens changed | The selected test supports correct causal masking |
| Model training | All three configurations completed 1,500 optimisation steps | Controlled training allows architectural comparison |
| Text generation | All configurations produced text with linguistic errors | Predictive improvements do not guarantee coherent stories |
| Model restoration | All three restored models matched original predictions on the tested batch | Saved parameters and configuration support inference reuse |
| Final export | 20 artefacts passed existence and size checks; ZIP contained 21 files including inventory | Persistent evidence and integrity checks support inspection and recovery |

The introductory exercise used a small repeated corpus rather than the TinyStories dataset. Its loss is not directly comparable with the main experiment.

## 3. Theoretical learning outcomes

### 3.1 Language modelling and tokenisation

The practical illustrates self-supervised next-character prediction. A target sequence is shifted one character forward relative to its input sequence, so the training labels are obtained directly from the text. Character-level tokenisation simplifies vocabulary construction, but words occupy multiple positions in the context window. Preserving the same vocabulary and identifier mapping is essential when restoring a model.

The vocabulary was derived exclusively from the training corpus. An unknown token was included to handle unsupported characters during encoding. No unknown characters were observed in the selected training or validation corpus. This does not guarantee that future prompts will contain only known characters.

### 3.2 Embeddings and positional information

The token embedding layer maps each character identifier to a trainable 64-dimensional vector. Learned positional embeddings represent the positions within the input window. Adding the two embeddings makes both token identity and position available to the Transformer stack.

The model supports a maximum context of 64 characters. The selected stories averaged 941.64 characters, so the model cannot directly attend to the entire average story at a single prediction step. During generation, earlier characters are discarded from the input window when it exceeds the context limit.

### 3.3 Attention, masking and Transformer blocks

Self-attention combines information from accessible sequence positions using query, key and value projections. Multi-head attention provides multiple representations in parallel. The causal mask blocks future positions to maintain the next-character prediction objective. For a sequence length of 64, the mask has 2,016 blocked positions and 2,080 permitted positions, including the diagonal.

The model uses PyTorch `TransformerEncoderLayer` components with causal masking, rather than a bidirectional encoder or full encoder-decoder translation architecture. Each layer includes multi-head self-attention, a position-wise feed-forward network with GELU activation, residual connections and layer normalisation. The output projection maps the hidden representation to vocabulary-sized logits. The functional prefix test supports the intended causal behaviour for the selected inputs.

### 3.4 Optimisation and evaluation

AdamW updates the model parameters using gradients from backpropagation. Cross-entropy measures the average negative log-probability of the correct next-character targets. Perplexity is the exponential of that loss. Lower values indicate better predictive performance when the same tokenisation and evaluation procedure are used.

The experiment used 15 defined epochs of 100 randomly sampled training batches each, not 15 complete passes through the corpus. The fixed evaluation procedure supports comparison between configurations. Epoch 0 represents evaluation before optimisation; its missing average training-update loss is intentional.

### 3.5 Autoregressive sampling

The model generates one character at a time by sampling from a probability distribution derived from the last-position logits. Temperature scaling controls the concentration of this distribution. The generation procedure preserves the prompt, crops the input to the context window and excludes the unknown token from sampling. A lower temperature may favour familiar patterns, but cannot ensure correct grammar or meaning.

## 4. Critical interpretation of experimental outcomes

### 4.1 Architectural trade-offs

| Experiment | Heads | Layers | Parameters | Validation loss | Perplexity | Duration (s) |
|---|---:|---:|---:|---:|---:|---:|
| A – Baseline | 2 | 2 | 80,844 | 1.5533 | 4.7271 | 12.0665 |
| B – More Heads | 4 | 2 | 80,844 | 1.5631 | 4.7736 | 12.4938 |
| C – More Layers | 2 | 4 | 147,788 | 1.4476 | 4.2531 | 19.6629 |

The baseline validation loss decreased from 4.4964 to 1.5533, a reduction of approximately 65.45%. Its perplexity decreased from 89.6909 to 4.7271. The deeper model achieved the best final measured validation performance. Increasing the attention head count alone did not improve the measured results.

The embedding dimension remained fixed at 64, meaning that the four-head model used 16 dimensions per head instead of 32. A reduction in per-head representation capacity is one possible explanation for the result, but attention-head behaviour was not separately measured. The four-layer model also increased the parameter count and required more computation. The baseline remains a reasonable candidate if computational economy is more important than the lowest measured validation loss.

![Comparative validation loss](../results/model_comparison_validation_loss.png)

### 4.2 Generalisation and evaluation limits

Final validation loss minus training evaluation loss was -0.0012, -0.0119 and -0.0010 for Models A, B and C respectively. The small observed gaps do not show clear evidence of substantial overfitting during the recorded training period. However, the evaluation uses sampled batches from a limited validation subset, and no independent final test dataset was used. A single random seed limits the confidence with which small differences can be attributed to architectural changes.

### 4.3 Statistical performance versus language quality

The baseline comparison output contained malformed words such as `coully`, `twought` and `explons`. The other models also produced spelling and narrative problems. These examples are retained in the original generation results rather than corrected manually.

The comparison shows why loss and perplexity should be complemented with qualitative inspection. A model may assign better probabilities to individual characters without producing a coherent narrative. The temperature comparison (0.5, 1.0 and 1.5) provides examples of the effects of sampling, not a general ranking of the settings. A structured human evaluation using more prompts and seeds would be necessary to assess story quality more reliably.

## 5. Practical competencies and evidence

The following are competencies addressed by the activity. The associated evidence establishes what was performed in the recorded workflow; it does not establish who performed each task or independently mastered each skill.

| Competency addressed | Supporting evidence in notebook |
|---|---|
| Python and GPU environment verification | Section 1: library and CUDA checks |
| Data exploration and quality checking | Section 3: story inspection and length statistics |
| Text preprocessing and encoding | Section 4: vocabulary and numerical tensor verification |
| Input-target preparation | Section 5: shape and alignment checks |
| Transformer architecture | Section 6: configuration, forward pass and causal test |
| Neural network optimisation | Section 7: reusable training function and recorded histories |
| Evaluation and visualisation | Section 8: loss, perplexity and generalisation plots |
| Sampling and generation | Section 9: temperature, prompt and repeated-generation tests |
| Controlled comparison | Section 10: independent model configurations and outputs |
| Model persistence and testing | Section 11: strict checkpoint loading and prediction comparison |
| Critical technical interpretation | Sections 12–15: analysis, challenges and limitations |
| Evidence management | Section 16: file inventory, checksums and final archive |

## 6. Reproducibility and responsible development

Fixed seeds, consistent batch sampling and saved configuration metadata improve experimental traceability. The repeated baseline generation test produced identical outputs under the selected conditions. The three restored models also produced matching logits and predictions, with maximum logit difference 0.0 on the selected validation batch. Neither finding guarantees identical behaviour on every device, software version or input.

The checkpoints preserve model weights and configuration, not the full optimiser and random generator states required for exact continuation of training. The notebook and supporting files are therefore important parts of the experimental record.

The final validation initially failed because the temporary Colab backup directory was no longer available after an apparent runtime reset. The original 17 files were recovered from the downloaded backup. Three verification CSVs were reconstructed from the recorded Section 11 screenshots; they are recovered records, not newly performed tests. The final archive passed its file inventory, ZIP integrity and SHA-256 checks. Those checks establish integrity of the recovered package, not independent scientific replication or byte-for-byte identity of the three reconstructed CSVs with their lost originals.

AI-assisted guidance, code development, analysis and documentation preparation, as well as external technical support, were involved in this practical. The lecturer-provided reference implementations must also be acknowledged. The student must accurately describe the extent of this assistance and their own contribution in the applicable declaration.

## 7. Individual Student Reflection

### 7.1 Personal Contribution and Learning Experience

This practical provided an opportunity to develop a better
understanding of how Transformer-based language models are
constructed, trained and evaluated.

The activity connected theoretical concepts introduced during
the lectures with practical examples involving character-level
tokenisation, attention mechanisms, model training and
autoregressive text generation.

I also reviewed the generated text samples, causal attention
verification, model restoration results and experimental
limitations to develop my understanding of Transformer-based
language modelling.

Through these activities, I developed a better understanding
of the relationship between model architecture, predictive
performance, computational efficiency and text-generation
quality.

AI-assisted guidance and external technical support were used
during implementation, troubleshooting, experimental analysis
and documentation preparation.


### 7.2 Understanding Technical Challenges

One of the more challenging concepts in this practical was
understanding the relationship between self-attention and
next-character prediction.

The causal masking experiment provides a useful practical
explanation of why a language model must not access future
tokens when predicting the next character.

When the future tokens were modified, the predictions for
the unchanged earlier positions remained identical. This
demonstrates how causal masking prevents future information
from influencing earlier predictions.

The practical also highlights the importance of checking
tensor dimensions, vocabulary mappings and model configurations
before proceeding with model training.

These verification procedures help identify implementation
problems before they affect experimental results.

### 7.3 Understanding Architectural Differences

The comparison between the three model configurations
demonstrated that increasing architectural complexity does
not automatically improve predictive performance.

Initially, it might seem reasonable to expect a model with
more attention heads to perform better because it can process
multiple attention representations.

However, the experimental results showed that increasing the
number of attention heads from two to four produced slightly
higher validation loss.

Since the embedding dimension remained unchanged, increasing
the number of attention heads reduced the dimensions available
to each individual head.

In contrast, increasing the number of Transformer layers
from two to four improved the final validation loss and
perplexity.

This comparison illustrates the importance of evaluating
architectural decisions through controlled experiments
rather than relying entirely on theoretical expectations.

### 7.4 Critical Evaluation of Generated Text

An important observation from the practical was the difference
between numerical performance and the quality of generated
text.

Although the models achieved considerable reductions in
validation loss and perplexity, their generated stories
continued to contain spelling errors, repeated expressions
and incomplete grammatical structures.

Experiment C achieved the lowest validation perplexity of
4.2531. However, its generated output did not consistently
demonstrate meaningful narrative development.

This indicates that a language model can become more
effective at predicting individual characters without
necessarily producing coherent stories.

Therefore, numerical measurements should be considered
alongside qualitative observations when evaluating
generative language models.

### 7.5 Model Selection and Computational Trade-offs

For an educational experiment with limited computational
resources, I would consider selecting Experiment A as the
initial model configuration.

The baseline model contained 80,844 trainable parameters
and achieved a final validation loss of 1.5533, with a
recorded training and evaluation duration of approximately
12.07 seconds.

Although Experiment C achieved a lower validation loss of
1.4476, it contained 147,788 parameters and required
approximately 19.66 seconds.

Experiment C would therefore be more suitable if predictive
performance were the main priority within the evaluated
configurations.

However, Experiment A provides a reasonable balance between
predictive performance, model complexity and computational
requirements.

This comparison demonstrates that selecting an appropriate
machine learning model depends on the intended application
and available resources rather than predictive performance
alone.

### 7.6 Reliability and Reproducibility

The model restoration experiments demonstrated the importance
of preserving trained parameters, architectural configurations
and tokenisation information.

All three restored models produced identical logits and
next-character predictions for the selected validation
inputs.

The temporary Google Colab storage issue also demonstrated
why experimental files should be regularly backed up.

Recovering the previously exported artefacts prevented the
need to repeat the original model training experiments.

These observations highlight the importance of reproducibility,
systematic verification and reliable file management in
machine learning development.

### 7.7 Future Learning and Investigation

If this practical were repeated, I would be interested in
investigating how larger training datasets, longer context
windows and alternative tokenisation methods influence
text-generation quality.

A future experiment could compare context lengths of 64,
128 and 256 tokens while maintaining the other main model
and training settings.

The comparison should consider validation loss, perplexity,
training duration, memory consumption and generated text
quality.

Repeating each configuration using multiple random seeds
would provide stronger evidence of whether the observed
differences are consistent.

I would also investigate structured qualitative evaluation
methods to assess grammatical accuracy, repetition,
contextual consistency and narrative coherence.

### 7.8 Overall Personal Reflection

Overall, this practical provides a valuable foundation
for understanding the internal operation of Transformer
language models.

It demonstrates that developing a language model involves
more than implementing an architecture and successfully
executing a training program.

Data preparation, architectural decisions, computational
efficiency, experimental design, systematic testing and
critical evaluation are equally important.

The findings also demonstrate the importance of recognising
the limitations of machine learning systems and avoiding
conclusions that are not supported by experimental evidence.

The knowledge covered during this practical provides a
foundation for further learning in large language models,
fine-tuning, advanced tokenisation techniques and
generative artificial intelligence.

## 8. Future learning objectives

| Proposed investigation | Learning objective | Suggested evidence |
|---|---|---|
| Repeat training with several seeds | Distinguish consistent effects from run-to-run variation | Mean and spread of validation results |
| Increase the context window | Investigate longer dependencies and computational cost | Validation results, generation samples and memory measurements |
| Compare character and subword tokenisation | Understand the trade-off between vocabulary size and sequence length | Tokenisation statistics and comparable text-quality assessments |
| Investigate larger datasets | Assess whether broader data improves predictive performance | Controlled dataset-size comparisons |
| Explore dropout and learning-rate schedules | Investigate optimisation and regularisation | Learning curves and independent validation |
| Compare top-k and top-p sampling | Assess diversity and repetition | Multiple generated samples under controlled settings |
| Use an untouched test subset | Strengthen final generalisation assessment | Test loss and appropriate qualitative evaluation |
| Save optimiser and random states | Explore resumable training | Interrupted-versus-resumed training checks |

These are proposed activities rather than completed experiments. Perplexity values across different tokenisation schemes should not be compared directly without accounting for the different token units.

## 9. Supporting evidence and conclusion

- [Completed notebook](../notebooks/Lab_03_Tiny_Transformer.ipynb)
- [Transformer architecture](01_Transformer_Architecture.md)
- [Experimental results](02_Experimental_Results.md)
- [Challenges and troubleshooting](03_Challenges_and_Troubleshooting.md)
- [Baseline performance summary](../results/baseline_performance_summary.csv)
- [Model comparison](../results/model_configuration_comparison.csv)
- [Temperature generation results](../results/baseline_temperature_results.csv)
- [Comparative generated text](../results/model_generation_comparison.csv)
- [Prediction equivalence records](../results/model_prediction_equivalence.csv)
- [Experimental inventory](../results/experimental_file_inventory.csv)

The recorded work demonstrates an educational workflow for building, training, evaluating and restoring a small causal Transformer. It also demonstrates why architectural decisions require empirical evaluation, why numerical metrics alone are insufficient for assessing generative quality, and why reproducible evidence and transparent reporting matter.
