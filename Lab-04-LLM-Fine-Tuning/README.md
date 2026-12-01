# Lab 04 - Fine-Tuning an LLM Using LoRA/QLoRA

## Laboratory information

| Information | Details |
|---|---|
| Module | PUSL3205 - Large Language Models and Generative AI |
| Student | Ishini Aluthwatta |
| Academic year | 2026/2027 |
| Application | Domain-specific customer support assistant |
| Business | TechPoint Computers (fictional) |
| Base model | HuggingFaceTB/SmolLM2-360M-Instruct |
| Method | Conventional LoRA, FP32, CPU |
| Status | Computational experiment completed; assessment and academic review outstanding |

## 1. Introduction and objectives

The laboratory investigates parameter-efficient fine-tuning of an existing instruction-tuned language model for a fictional computer retailer. Unlike Lab 03, which trained a small Transformer from scratch, this activity adapts pretrained weights through additional low-rank matrices. The goal is to investigate whether a small supervised dataset can improve customer-support behaviour within a resource-constrained environment, not to claim that a production-ready assistant has been developed.

The experimental objectives include understanding transfer learning, LoRA and QLoRA; preparing and validating domain-specific data; establishing an original-model baseline; configuring and executing supervised fine-tuning; examining numerical and application-level outcomes; documenting technical challenges; and preserving and restoring the trained adapter. QLoRA is covered theoretically only.

## 2. Environment and tools

Initial verification identified a Tesla T4 GPU, but subsequent Colab usage restrictions prevented continued GPU execution. Kaggle phone verification could not be completed. The actual training therefore used Google Colab CPU with two logical cores, two PyTorch threads, approximately 12.67 GiB system RAM, Python 3.13.18 and PyTorch 2.14.1+cpu. The experiment used FP32 without quantisation. The seed was 42.

The implementation uses Transformers for model loading and generation, Datasets for dataset construction, PEFT for LoRA, TRL for supervised fine-tuning, Accelerate for training support, Safetensors for adapter storage, Pandas and NumPy for analysis, Matplotlib for visualisation and psutil for resource measurements. Git and GitHub preserve the portfolio. The [dependency version record](results/dependency_versions.csv) identifies the installed software. TorchAO was removed after an optional-dependency incompatibility; it was not needed for conventional LoRA.

Evidence: [GPU restriction](screenshots/04_Colab_GPU_Usage_Limit.png), [CPU environment](screenshots/05_Revised_Computational_Environment.png), [dependency verification](screenshots/08_Dependency_Version_Verification.png).

## 3. Dataset

The fictional dataset contains 80 question-and-answer records in ten knowledge categories: business operations, products and accessories, warranty policies, repair services, payment methods, delivery and collection, returns and replacements, technical support, customer service procedures and unknown information handling.

| Subset | Records | Use |
|---|---:|---|
| Training | 50 | Adapter optimisation |
| Validation | 10 | Prediction performance during training |
| Independent test | 20 | Final response comparison |
| Total | 80 | Complete synthetic dataset |

All eleven structural checks passed. IDs and exact questions are disjoint between splits; however, the reference answers for validation and test questions already appear in training. The held-out test set measures alternative wording of known facts, not acquisition of unseen information. The dataset is synthetic and does not represent actual commercial policies.

[Master dataset](datasets/techpoint_qa_dataset.csv) · [Training](datasets/train_dataset.csv) · [Validation](datasets/validation_dataset.csv) · [Test](datasets/test_dataset.csv) · [Dataset preparation](documentation/02_Dataset_Preparation.md)

![Dataset distribution](results/dataset_category_distribution.png)

## 4. Model architecture and adaptation

| Property | Value |
|---|---|
| Architecture | LlamaForCausalLM |
| Base parameters | 361,821,120 |
| Transformer layers | 32 |
| Hidden dimension | 960 |
| Attention heads / key-value heads | 15 / 5 |
| Intermediate dimension | 2560 |
| Vocabulary | 49,152 |
| Model context limit | 8192 |
| LoRA targets | q_proj and v_proj |
| Rank / alpha / dropout | 8 / 16 / 0.05 |
| Adapted parameters | 362,640,320 |
| Trainable adapter parameters | 819,200 (0.2259% of adapted total) |
| Frozen base parameters | 361,821,120 |

The base model was selected for computational feasibility, not established superiority. Query and value projection modules were adapted across all 32 layers. The original weights were frozen. The adapter is separate from the base model and does not contain a standalone language model.

[Architecture record](results/base_model_architecture.csv) · [LoRA configuration](results/lora_configuration.csv) · [Architecture documentation](documentation/01_Fine_Tuning_Architecture.md)

## 5. Experimental methodology

The notebook contains sixteen main sections: environment setup; theory; dataset preparation; model loading and tokenisation; baseline evaluation; LoRA configuration; training preparation; supervised fine-tuning; training analysis; comparative evaluation; adapter restoration; critical discussion; troubleshooting; learning outcomes; conclusions and references; and final archive validation.

The same system instruction, base model revision, evaluation IDs, prompt formatting and greedy decoding settings (64 new tokens maximum) were retained for the original and adapted models. Ten training questions and twenty held-out questions were evaluated. The original responses were saved before training.

Training used two epochs, batch size one, gradient accumulation two (effective batch size two), maximum sequence length 128, AdamW, initial learning rate 0.0002 and linear scheduling. Completion-only labels excluded prompt and padding positions while retaining genuine EOS tokens. All 60 development records passed label verification. A preliminary forward/backward test made no optimiser updates; the full run completed 50 updates in approximately 390.0952 seconds.

[Training configuration](results/training_configuration.csv) · [Masking verification](results/completion_loss_masking.csv) · [Training execution](screenshots/46_Supervised_Fine_Tuning_Execution.png)

## 6. Training performance

| Epoch | Optimiser Updates | Validation Loss | Derived Perplexity | Token Accuracy (%) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 2.0686 | 7.9136 | 59.8104 |
| 1 | 25 | 1.825 | 6.2026 | 62.788 |
| 2 | 50 | 1.7613 | 5.8203 | 62.9368 |

The overall reported training loss was 1.657814. Validation loss fell by 14.8525%, derived perplexity by 26.4524%, and mean validation token accuracy increased by 3.1264 percentage points. All 128 inspected adapter tensors changed and remained finite. These are token prediction and optimisation measurements, not factual response accuracy.

![Validation loss](results/validation_loss_curve.png)

![Validation token accuracy](results/validation_token_accuracy_curve.png)

## 7. Comparative response evaluation

Each of the 60 responses was scored using five criteria (0–2 each, maximum 10): factual correctness, relevance, completeness, business policy consistency, and clarity/readability. Unsupported claims and unknown-information handling were recorded separately. Model labels were concealed in the initial review template, but reviewer independence and inter-rater agreement were not established.

| Model | Evaluation Group | Responses | Total Quality Score | Mean Quality Score | Quality Score (%) |
| --- | --- | --- | --- | --- | --- |
| Original | Overall | 30 | 170 | 5.6667 | 56.6667 |
| Original | Training | 10 | 58 | 5.8 | 58 |
| Original | Independent Test | 20 | 112 | 5.6 | 56 |
| Fine-tuned | Overall | 30 | 193 | 6.4333 | 64.3333 |
| Fine-tuned | Training | 10 | 64 | 6.4 | 64 |
| Fine-tuned | Independent Test | 20 | 129 | 6.45 | 64.5 |

| Additional result | Original | Fine-tuned |
|---|---:|---:|
| Mean factual correctness (out of 2) | 0.3667 | 0.4000 |
| Unsupported claim rate | 80.00% | 83.33% |
| Appropriate unknown handling | 18.75% | 6.25% |
| Normalised exact match | 0% | 0% |
| Mean generated tokens | 36.80 | 17.77 |
| Mean generation seconds | 8.2474 | 4.5318 |
| EOS terminations | 24/30 | 30/30 |

Fifteen paired scores improved, twelve were unchanged and three regressed. Seven categories improved, two were unchanged and one regressed. Quality percentages are normalised rubric scores, not percentages of factually correct answers. Faster overall responses primarily reflect shorter generations; per-token speed superiority was not demonstrated.

![Response quality](results/comparative_response_quality.png)

![Unsupported claims](results/comparative_unsupported_claim_rates.png)

![Paired outcomes](results/paired_quality_outcomes.png)

### Assessment review limitation

The current archived assessment record R044 (original response to Q009) contains an inconsistency: its note states that the response starts with the correct answer, but the preserved response contains a generic capability disclaimer and ends mid-sentence without confirming the products sold. The record currently scores 6/10, including 2/2 for completeness. It requires reassessment by the actual reviewer. All quality scores in this document reproduce the current archived results and are provisional with respect to that review. No scores or experimental files have been silently changed. If the reviewer changes the assessment, regenerate the dependent tables, charts, summaries, inventories and archives, and update all affected notebook and documentation statements. No further training is needed for an assessment-only correction.

See [Experimental Results](documentation/03_Experimental_Results.md) for the detailed analysis.

## 8. Principal findings and limitations

The run demonstrates feasible CPU-based LoRA adaptation with only a small proportion of parameters trained. Validation predictions improved and responses became more concise. Nevertheless, the location remained incorrectly reported as New York City for Q008, the refurbished warranty remained incorrectly reported as twelve months for Q023, and unknown information was sometimes presented as confirmed policy. The overall unsupported-claim rate increased and appropriate uncertainty handling declined. The model is not suitable for unsupervised customer support.

The small synthetic dataset, one model, one rank configuration, two epochs, one seed, subjective assessment, lack of a measured QLoRA comparison and lack of cross-platform tests limit the generalisability of the findings. Future work could compare configurations on validation data, expand the verified dataset, use independent reviewers and investigate retrieval-augmented generation (RAG) for verified business knowledge.

## 9. Adapter storage and restoration

The [saved adapter directory](models/techpoint_lora_adapter/) contains seven files including the 3,293,480-byte Safetensors weight file, configuration, tokeniser and experiment metadata. Base model revision: `a10cc1512eabd3dde888204e902eca88bddb4951`.

All 15 saved-adapter checks passed; 128 tensors (819,200 adapter parameters) matched exactly; all 30 prompts produced identical token IDs and attention masks; five selected next-token tests had maximum logit difference 0.0; and five selected responses were reproduced exactly. Restoration required no optimiser updates. This establishes tested inference equivalence, not factual correctness or exact training continuation.

[Restoration summary](results/model_restoration_summary.csv) · [Parameter equivalence](results/adapter_parameter_equivalence.csv) · [Prediction equivalence](results/restored_model_prediction_equivalence.csv) · [Generation equivalence](results/restored_model_generation_equivalence.csv)

## 10. Technical challenges

Issues included GPU usage limits, dataset consistency corrections, TorchAO 0.10.0 incompatibility with PEFT, clean model reconstruction, completion-only masking with shared PAD/EOS token IDs, CPU feasibility, lengthy inference, CSV classification formatting and duplicate upload filenames. Each was addressed or accommodated through verification, configuration changes, data-format correction or incremental backups. Factual reliability remains an experimental limitation, not a resolved software defect.

See [Challenges and Troubleshooting](documentation/04_Challenges_and_Troubleshooting.md).

## 11. Repository organisation and evidence

```text
Lab-04-LLM-Fine-Tuning/
|-- README.md
|-- datasets/                    4 files
|-- documentation/               5 Markdown files
|-- models/
|   `-- techpoint_lora_adapter/   7 files
|-- notebooks/                   1 notebook
|-- results/                     62 files
`-- screenshots/                 94 PNG files
```

The directory listing and local verification account for 174 files before any Git attribute file is added. The final experimental ZIP contains 73 files (four datasets, seven model artefacts, 62 results). Its inventory lists 72 files because it excludes itself. The recorded 26 consistency checks passed; local SHA-256 checks passed for all 72 entries. All 94 screenshot signatures were valid, with no missing main number from 01 to 90. These checks preserve evidence, not the correctness of every subjective judgement.

[Final consistency validation](results/final_experimental_validation.csv) · [Final inventory](results/final_experimental_file_inventory.csv) · [Archive verification screenshot](screenshots/88_Final_Experimental_Archive_Verification.png)

## 12. Supporting documentation

| Document | Content |
|---|---|
| [01 Fine-Tuning Architecture](documentation/01_Fine_Tuning_Architecture.md) | Theory, model and adapter design, masking, optimisation and restoration |
| [02 Dataset Preparation](documentation/02_Dataset_Preparation.md) | Synthetic knowledge, data splits, validation and tokenisation |
| [03 Experimental Results](documentation/03_Experimental_Results.md) | Quantitative and qualitative evidence, limitations and examples |
| [04 Challenges and Troubleshooting](documentation/04_Challenges_and_Troubleshooting.md) | Actual issues, corrective actions and verification |
| [05 Observations and Learning Outcomes](documentation/05_Observations_and_Learning_Outcomes.md) | Conceptual outcomes, responsible AI and individual review |

## 13. Notebook and reproducibility guidance

Open [Lab_04_LLM_Fine_Tuning.ipynb](notebooks/Lab_04_LLM_Fine_Tuning.ipynb) to inspect the preserved code and outputs. For a new execution, first configure a compatible environment, install and verify the recorded dependencies, obtain the exact dataset and base revision, and follow the notebook in sequence. For inference-only restoration, use the saved adapter, tokenizer and pinned base revision described in Section 11 of the notebook. No full pretrained weights are bundled. Some notebook cells require uploaded datasets, assessment files and earlier backups; the notebook is not claimed to run unattended from a fresh runtime. Do not rerun training just to inspect existing results. Hardware, versions and runtime differences may change resource measurements and numerical results.

## 14. Academic integrity and responsible AI

This is an individual portfolio activity based on lecturer materials. AI-assisted and external technical/documentation support were used during planning, dataset development, implementation, troubleshooting, analysis and documentation preparation. The recorded computations were executed in Google Colab. The role of any AI or external support in the response assessment must also be disclosed accurately. The student must confirm their own participation, reflections, assessment decisions and accompanying Generative AI Declaration. No independent authorship is inferred from file ownership or successful program execution.

## 15. References

- Vaswani, A. et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762).
- Hu, E.J. et al. (2022). [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685).
- Dettmers, T. et al. (2023). [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314).
- Lewis, P. et al. (2020). [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401).
- Hugging Face. [SmolLM2 model card](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct), [PEFT documentation](https://huggingface.co/docs/peft/), [TRL documentation](https://huggingface.co/docs/trl/).
- PyTorch. [Reproducibility documentation](https://docs.pytorch.org/docs/stable/notes/randomness.html).

The notebook contains the full reference section. The student should confirm lecturer material details and actual access dates.

## 16. Conclusion

The experiment establishes successful implementation and restoration of conventional LoRA in a restricted CPU environment. It does not establish dependable business knowledge acquisition. The preserved failures and successes provide a basis for critical evaluation and future RAG-based experiments.
