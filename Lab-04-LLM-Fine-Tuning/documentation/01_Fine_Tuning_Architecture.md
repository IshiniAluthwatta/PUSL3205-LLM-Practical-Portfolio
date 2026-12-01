# Fine-Tuning Architecture

**Module:** PUSL3205 – Large Language Models and Generative AI

**Laboratory:** Lab 04 – Fine-Tuning an LLM Using LoRA/QLoRA

**Academic year:** 2026/2027

## 1. Purpose and theoretical foundation

The experiment adapts an existing instruction-tuned causal language model rather than training one from random initialisation. Transfer learning reuses representations learned in earlier training. A causal Transformer predicts the next token given the preceding context. Attention-based sequence modelling is grounded in Vaswani et al. (2017). This architecture is appropriate for generating conversational completions, but its prior language knowledge is not a verified source of fictional business facts.

## 2. Selected base model

The base model is `HuggingFaceTB/SmolLM2-360M-Instruct`, pinned to revision `a10cc1512eabd3dde888204e902eca88bddb4951`. Its LlamaForCausalLM architecture has 32 layers, hidden size 960, 15 attention heads, 5 key-value heads, intermediate dimension 2560, vocabulary 49,152 and context limit 8192. The observed unique parameter count is 361,821,120. Grouped-query attention shares key/value heads among query heads; here the ratio is 15:5, or three query heads per key-value head. Head dimension is 960/15 = 64, so the value projection output dimension is 5 × 64 = 320. The query projection output dimension is 15 × 64 = 960.

The FP32 model parameter storage is approximately 1.3479 GiB, excluding activations, caches, optimiser states and Python overhead. The initial model load took 16.887 seconds in the observed CPU run. These are environment-specific measurements.

[Model configuration](../results/base_model_architecture.csv) · [Model loading evidence](../screenshots/21_Base_Model_Loading_and_Resource_Monitoring.png)

## 3. LoRA mathematical formulation

LoRA (Hu et al., 2022) expresses an effective matrix as:

$$
W = W_0 + \frac{\alpha}{r}BA
$$

For a frozen matrix of shape `d_out × d_in`, A has shape `r × d_in` and B has shape `d_out × r`. The number of trainable coefficients is `r × (d_in + d_out)` rather than `d_in × d_out`. The experiment uses rank 8 and alpha 16, giving scaling 2.0, dropout 0.05, no trainable bias and causal language modelling task type.

| Projection | Instances | Input | Output | Parameters per adapter | Total adapter parameters |
|---|---:|---:|---:|---:|---:|
| q_proj | 32 | 960 | 960 | 15,360 | 491,520 |
| v_proj | 32 | 960 | 320 | 10,240 | 327,680 |
| Total | 64 | - | - | - | 819,200 |

There are two low-rank tensors for each of the 64 target module instances, hence 128 tensors. The adapted model has 362,640,320 parameters in total. The trainable proportion is 819,200 / 362,640,320 × 100 ≈ 0.2259%. The base count of 361,821,120 remains frozen. This reduction in trainable parameters reduces optimiser state requirements, not the need to load and execute the base weights.

[Target module inspection](../screenshots/34_LoRA_Target_Module_Inspection.png) · [LoRA configuration](../results/lora_configuration.csv) · [Parameter summary](../results/lora_parameter_summary.csv)

## 4. LoRA versus QLoRA and full fine-tuning

| Method | Base weights | Trainable components | Executed here? |
|---|---|---|---|
| Full fine-tuning | Typically floating point or mixed precision | All or most base parameters | No |
| Conventional LoRA | Frozen, FP32 in this run | Low-rank adapter matrices | Yes |
| QLoRA | Frozen quantised base (commonly 4-bit) | Low-rank adapter matrices | No; theory only |

QLoRA combines low-rank adaptation with quantised frozen weights to reduce memory demands (Dettmers et al., 2023). The original GPU plan was revised after GPU resource restrictions. No measurements establish whether QLoRA would outperform the selected LoRA method. The installed bitsandbytes library is not evidence that quantisation was used.

## 5. Implementation architecture

```mermaid
flowchart TD
    A[Verified synthetic Q and A dataset] --> B[Train and validation conversations]
    B --> C[Chat template and tokenizer]
    C --> D[Completion-only labels]
    E[Pretrained model pinned revision] --> F[Frozen base plus LoRA adapters]
    D --> G[Supervised fine-tuning]
    F --> G
    G --> H[Saved adapter and tokenizer]
    H --> I[Restored inference model]
    E --> I
    I --> J[Prediction and generation verification]
    E --> K[Preserved original responses]
    G --> L[Fine-tuned responses]
    K --> M[Paired evaluation]
    L --> M
```

The actual baseline was generated before adapter insertion. A clean base was reconstructed after the optional TorchAO dependency error. Before training, the initial adapter produced the same tested logits as the original model (maximum difference 0.0), confirming that this initialisation did not alter the tested prediction. This does not prove equality for every possible input.

[Clean base recovery](../screenshots/35c_Clean_Base_Model_Recovery.png) · [Initialisation equivalence](../screenshots/38_LoRA_Initialisation_Equivalence_Verification.png)

## 6. Tokenisation and supervised objective

The chat template distinguishes system, user and assistant messages. The system instruction requests clear, concise support and appropriate acknowledgement of unknown information. The training conversation adds an expected assistant completion. The tokeniser maps the conversation to token IDs; BOS is 1 and EOS/PAD share ID 2. The maximum observed development sequence was 95 tokens; 128 was chosen to avoid observed truncation. Padding and genuine EOS therefore cannot be distinguished solely by token ID.

Completion-only masking uses ignored labels (`-100`) for the prompt and padding positions. The assistant completion and genuine termination tokens remain supervised. Causal cross-entropy uses the model's shifted predictions for the next supervised token. The prompt remains context even though its labels are ignored. All 60 development records passed the masking check; the mixed-length batch test confirmed 20 padding positions were masked and genuine EOS was preserved.

[Completion masking](../results/completion_loss_masking.csv) · [Padding evidence](../screenshots/42_Padding_and_Supervised_Token_Inspection.png)

## 7. Training design and feasibility

| Parameter | Value |
| --- | --- |
| Training epochs | 2 |
| Training batch size | 1 |
| Evaluation batch size | 1 |
| Gradient accumulation | 2 |
| Effective batch size | 2 |
| Learning rate | 0.0002 |
| Optimiser | OptimizerNames.ADAMW_TORCH |
| Scheduler | SchedulerType.LINEAR |
| Maximum sequence length | 128 |
| Completion-only loss | True |
| Sequence packing | False |
| Gradient checkpointing | False |
| FP16 | False |
| BF16 | False |
| Execution device | cpu |
| Evaluation strategy | Epoch |
| Checkpoint strategy | Epoch |
| Random seed | 42 |

With 50 training examples, batch size 1 and accumulation 2, each epoch has 25 optimiser updates; two epochs yield 50 updates. AdamW and linear learning-rate scheduling were used. The single-example feasibility test confirmed finite gradients, no frozen-tensor gradients, and unchanged adapter weights before optimisation. Initially only 64 of 128 adapter tensors had non-zero gradients, which is compatible with a low-rank initialisation where one matrix is zero; this does not imply that the other tensors can never learn. All 128 tensors subsequently changed during the completed training run. The measured end-to-end training duration was 390.0952 seconds.

[Feasibility test](../screenshots/43_CPU_Training_Feasibility_Test.png) · [Training configuration](../results/training_configuration.csv) · [Adapter changes](../results/adapter_parameter_changes.csv)

## 8. Generation and controlled evaluation

The model generates tokens autoregressively with greedy decoding (`do_sample=False`, one beam), a 64-token cap and consistent prompt formatting. Both original and adapted models used the same 30 question IDs, system instruction, base revision, CPU configuration and dataset checksum. Greedy decoding reduces sampling variability but does not guarantee cross-platform deterministic outputs. Evaluation uses both training probes and held-out question formulations; only the latter serve as the final test subset.

[Baseline configuration](../results/baseline_evaluation_configuration.json) · [Comparative verification](../results/comparative_configuration_verification.csv)

## 9. Persistence and inference restoration

The [adapter directory](../models/techpoint_lora_adapter/) includes adapter weights, configuration, tokeniser, template, metadata and generated model README. The weight file occupies 3,293,480 bytes. For restoration, reconstruct the same pretrained base revision and load the saved adapter using PEFT in inference mode (`is_trainable=False`). Use the saved tokeniser and the recorded chat template and generation settings. See notebook Section 11 for the implementation and observed results. The archived model artefacts do not provide the complete optimiser and scheduler state for exact training continuation.

All 128 tensors matched saved weights, all 30 tested token sequences and attention masks matched, and five selected next-token predictions and generated responses were exactly reproduced. The restored model had zero trainable parameters and required no additional optimiser updates. This confirms the tested restoration path, not the correctness of the responses or universal reproducibility.

[Adapter configuration](../models/techpoint_lora_adapter/adapter_config.json) · [Experiment metadata](../models/techpoint_lora_adapter/experiment_metadata.json) · [Restoration summary](../results/model_restoration_summary.csv)

## 10. Design limitations and references

The low-rank configuration was selected for feasibility; no rank sweep, larger model comparison, full-model comparison or QLoRA training was conducted. A fixed small dataset, short training and single seed restrict conclusions. Freezing the base does not guarantee that behaviour is preserved while adapters are active. The experiment is an educational prototype.

References: [Vaswani et al. (2017)](https://arxiv.org/abs/1706.03762), [Hu et al. (2022)](https://arxiv.org/abs/2106.09685), [Dettmers et al. (2023)](https://arxiv.org/abs/2305.14314), [PEFT LoRA documentation](https://huggingface.co/docs/peft/en/developer_guides/lora), [TRL SFT documentation](https://huggingface.co/docs/trl/en/sft_trainer), and the [base model card](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct). See [notebook](../notebooks/Lab_04_LLM_Fine_Tuning.ipynb) Sections 2, 4, 6, 7, 8 and 11.
