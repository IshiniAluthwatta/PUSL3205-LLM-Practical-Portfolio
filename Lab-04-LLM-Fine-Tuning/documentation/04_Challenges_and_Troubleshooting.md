# Challenges and Troubleshooting

**Module:** PUSL3205 – Large Language Models and Generative AI

**Laboratory:** Lab 04 – Fine-Tuning an LLM Using LoRA/QLoRA

**Academic year:** 2026/2027

## 1. Troubleshooting approach

The experimental workflow distinguishes environment and software failures from data quality issues and model limitations. Corrective actions were followed by verification where evidence exists. A passed check is evidence for the specific condition examined, not a guarantee of the entire experiment's scientific validity. The following cases are based on recorded execution and screenshots.

## 2. Computational environment and cloud constraints

### Initial CPU-only runtime

The first environment verification reported CPU-only PyTorch and CUDA unavailable. A GPU-enabled Colab runtime was requested and subsequently identified a Tesla T4 with approximately 14.56 GiB reported GPU memory. `nvidia-smi` confirmed the device. This initial success did not guarantee continued access.

Evidence: [initial environment](../screenshots/01_Environment_and_GPU_Verification.png), [GPU verification](../screenshots/02_Environment_and_GPU_Verification.png), [GPU hardware](../screenshots/03_GPU_Hardware_Information.png).

### GPU usage restriction and unavailable alternative

Colab displayed a GPU backend connection restriction due to usage limits. Kaggle was considered, but phone verification code delivery failed, so it was not used. These were platform-access constraints rather than implementation defects. The actual experiment switched to a CPU runtime. No GPU training results are claimed.

Evidence: [Colab usage limit](../screenshots/04_Colab_GPU_Usage_Limit.png), [revised environment](../screenshots/05_Revised_Computational_Environment.png).

### CPU resource constraints

The revised runtime had two logical cores and about 12.67 GiB RAM. Full model optimisation was avoided; a small instruction-tuned model, FP32 LoRA, batch size 1, accumulation 2 and sequence length 128 were chosen. A matrix multiplication verified device operation. The forward/backward feasibility test examined loss, finite gradients, frozen weights and resource snapshots without performing an optimiser update. Full training then completed 50 updates in 390.0952 seconds. These measurements establish feasibility under the selected constraints, not peak-memory or GPU superiority.

Evidence: [CPU computation](../screenshots/06_Computational_Verification.png), [CPU training feasibility](../screenshots/43_CPU_Training_Feasibility_Test.png), [training execution](../screenshots/46_Supervised_Fine_Tuning_Execution.png).

## 3. Dataset consistency and separation

The initial dataset required revisions to reference information. The corrected 80-record file retained its original five-column schema and split allocation. Structural validation passed all 11 checks. The final master contains 14,926 bytes; its digest and subsets were preserved. The review distinguished specified facts from unspecified policies, avoiding invented addresses, phone numbers or commercial terms. Exact ID/question separation passed, and no lexical similarity exceeded 0.85. Shared reference answers remain an explicit methodological limitation rather than a defect resolved by lexical deduplication.

Evidence: [dataset loading](../screenshots/11_Domain_Dataset_Loading.png), [quality checks](../results/dataset_quality_verification.csv), [separation](../results/dataset_separation_verification.csv), [similarity](../results/question_similarity_analysis.csv).

## 4. TorchAO compatibility failure

**Symptom.** `get_peft_model()` raised an ImportError because TorchAO 0.10.0 was installed and the PEFT error indicated support for versions above 0.16.0. The principal libraries had imported successfully, but optional dependency checks still occurred during adapter insertion.

**Correction.** TorchAO was not required for the selected non-quantised LoRA run. The incompatible optional package was removed with `%pip uninstall -y torchao`; the package metadata and PEFT availability check confirmed it was no longer available. This is specific to the recorded environment, not a general instruction to uninstall TorchAO for quantised workflows. In a different environment, use a compatible dependency set or restart/re-import as required by the runtime.

**Verification.** The compatibility test passed and subsequent adapter initialisation succeeded. PEFT remained installed and quantisation was disabled. The dependency version record is preserved, with troubleshooting evidence identifying the removed optional package.

Evidence: [original ImportError](../screenshots/35a_TorchAO_Dependency_Compatibility_Error.png), [compatibility resolution](../screenshots/35b_TorchAO_Compatibility_Resolution.png), [successful initialisation](../screenshots/36_LoRA_Adapter_Initialisation.png).

## 5. Clean model recovery after failed insertion

A failed model modification may leave uncertain in-memory state. Rather than assume that the previous object remained unmodified, the original pinned base revision was reloaded. Verification confirmed 361,821,120 parameters, zero existing LoRA parameters and inference mode. The corrected adapter introduced the expected 819,200 trainable parameters. The initial prediction equivalence test reported maximum logit difference 0.0. The correction avoided contamination from a partially applied adapter.

Evidence: [clean recovery](../screenshots/35c_Clean_Base_Model_Recovery.png), [parameter verification](../screenshots/37_Trainable_and_Frozen_Parameter_Verification.png), [initialisation equivalence](../screenshots/38_LoRA_Initialisation_Equivalence_Verification.png).

## 6. Completion masking and padding

The shared EOS/PAD identifier created a risk of masking legitimate termination tokens if all matching token IDs were treated as padding. Prompt positions should be ignored for completion-only training, while padding positions must be identified separately from valid completion tokens. The processed labels were inspected across all 60 development examples; prompt masking and EOS preservation passed for all records. A mixed-length batch verified 20 padding positions and preservation of two supervised EOS tokens. This was a preventive validation of the learning objective rather than evidence that an incorrect training run was performed.

Evidence: [masking CSV](../results/completion_loss_masking.csv), [padding inspection](../screenshots/42_Padding_and_Supervised_Token_Inspection.png).

## 7. Training feasibility and optimisation monitoring

Before full training, a representative example was evaluated with forward and backward propagation. Initial supervised loss was 1.283316, combined computation 8.1892 seconds; 128 trainable tensors had gradients, 64 had non-zero gradients, all calculated gradients were finite, no frozen tensors received gradients, and no optimiser updates occurred. Full optimisation then changed all 128 inspected adapter tensors. Checkpoints at steps 25 and 50 contained adapter files. The distinction between a gradient test and an optimiser update prevents accidental claims of earlier training.

Evidence: [feasibility](../screenshots/43_CPU_Training_Feasibility_Test.png), [readiness](../screenshots/44_Pre_Training_Readiness_Verification.png), [checkpoint verification](../results/checkpoint_verification.csv), [parameter changes](../results/adapter_parameter_changes.csv).

## 8. Inference length and preservation

CPU generation was slow for some original responses, and six reached the 64-token cap. Greedy decoding, a fixed generation limit and incremental result checkpoints were used to preserve the original and fine-tuned response sets. Both models completed 30 outputs. The adapted outputs were shorter and all terminated with EOS. This supports a difference in response behaviour but not necessarily per-token computational efficiency or better factual correctness. The original truncated text was retained rather than manually completed.

Evidence: [baseline inference](../screenshots/30_Full_Baseline_Response_Generation.png), [fine-tuned generation](../screenshots/60_Fine_Tuned_Model_Response_Generation.png), [comparative inference](../results/comparative_inference_performance.csv).

## 9. Assessment CSV classification mismatch

The completed review import raised an AssertionError at `unsupported_values.isin([0, 1]).all()`. The assessment used descriptive classifications where the validation expected numeric representations. The recorded correction converted Yes/No to 1/0, and unknown-information handling to Appropriate=1, Inappropriate=0, Not Applicable=NA. Original question text, responses and evaluation decisions were intended to remain unchanged. Classification normalisation is not a factual reassessment. The corrected import ultimately validated 60 records and 300 quality scores.

Evidence: [completed assessment](../results/human_evaluation_completed.csv), [validated assessment](../results/validated_human_evaluation_results.csv), [validation output](../screenshots/67_Completed_Human_Evaluation_Validation.png). The original error was observed during the workflow; a separate screenshot of that error is not required by this evidence index.

## 10. Duplicate upload filename

A second AssertionError occurred when Colab saved an uploaded replacement CSV as `human_evaluation_completed (1).csv`, while the code expected `human_evaluation_completed.csv`. The obsolete runtime copy was removed and the corrected file uploaded under the intended name. The import then passed. This was a file naming problem rather than a defect in the generated responses. Keep backups outside the temporary runtime and check the actual filename before importing.

Evidence: [completed human evaluation validation](../screenshots/67_Completed_Human_Evaluation_Validation.png).

## 11. Application-level factual errors

Improved validation performance did not prevent incorrect business information. Q008 retained the wrong city and Q023 retained the wrong warranty duration. The overall unsupported claim rate increased from 80.00% to 83.33% and appropriate uncertainty handling decreased from 18.75% to 6.25%. The structured assessment and paired comparison exposed failures hidden by aggregate quality or exact-match metrics. These problems remain unresolved and should not be labelled as successfully fixed software bugs. Future work may involve stronger training examples, verified retrieval and human escalation.

### Outstanding review issue

The current archived assessment record R044 (original response to Q009) contains an inconsistency: its note states that the response starts with the correct answer, but the preserved response contains a generic capability disclaimer and ends mid-sentence without confirming the products sold. The record currently scores 6/10, including 2/2 for completeness. It requires reassessment by the actual reviewer. All quality scores in this document reproduce the current archived results and are provisional with respect to that review. No scores or experimental files have been silently changed. If the reviewer changes the assessment, regenerate the dependent tables, charts, summaries, inventories and archives, and update all affected notebook and documentation statements. No further training is needed for an assessment-only correction.

Evidence: [paired responses](../results/paired_model_response_comparison.csv), [claim analysis](../results/unsupported_claim_analysis.csv), [paired quality scores](../results/paired_response_quality_scores.csv).

## 12. Temporary storage and experimental backups

Colab runtime files can disappear after a disconnection or restart. Incremental ZIP backups were created at major stages: dataset (11 files), baseline (18), trained adapter (35), comparative generation (50), response quality analysis (65), restoration (71) and final archive (73). These counts are the recorded archive scopes, not the number of new files at each stage. The final archive includes 72 inventoried entries plus the inventory itself. ZIP validation and SHA-256 checks passed; the user's local validation also passed all 72 entries. The notebook and screenshots are preserved separately.

Evidence: [dataset backup](../screenshots/18_Interim_Dataset_Backup_Verification.png), [baseline backup](../screenshots/33_Baseline_Experimental_Backup_Verification.png), [adapter backup](../screenshots/48_Trained_Adapter_Backup_Verification.png), [comparative backup](../screenshots/65_Comparative_Evaluation_Backup_Verification.png), [quality backup](../screenshots/77_Response_Quality_Analysis_Backup.png), [restoration backup](../screenshots/84_Model_Restoration_Summary_and_Backup.png), [final archive](../screenshots/88_Final_Experimental_Archive_Verification.png).

## 13. Local repository preservation considerations

The local verification reports 174 files, 94 valid PNG signatures and all screenshot numbers 01–90. The existing Git ignore rules exclude the saved `adapter_model.safetensors`. If the adapter is permitted to be shared, explicitly stage that specific file without broadly weakening the ignore rules. Git text conversion can alter checksum-protected CSV, JSON, Markdown or Jinja files. Byte-preservation attributes should cover the archived datasets, models and results before staging; the inventory itself must also retain its original bytes. Verify staged file bytes against the inventory before committing. Do not edit the archived adapter README while replacing the main laboratory README.

## 14. Technical learning summary

The recorded activities illustrate the importance of dependency compatibility, controlled state recovery, pre-training validation, careful label construction, checkpointing, data-format validation and transparent documentation. A technical check may pass even while model answers remain incorrect. The student's own troubleshooting contribution and assistance received must be confirmed in the notebook's individual reflection and declaration. See [notebook](../notebooks/Lab_04_LLM_Fine_Tuning.ipynb) Section 13.
