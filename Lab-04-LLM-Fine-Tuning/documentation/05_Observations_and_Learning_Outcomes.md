# Observations and Learning Outcomes

**Module:** PUSL3205 – Large Language Models and Generative AI

**Laboratory:** Lab 04 – Fine-Tuning an LLM Using LoRA/QLoRA

**Academic year:** 2026/2027

## 1. Purpose and interpretation

The recorded activity connects theoretical language modelling concepts with an actual small-scale adaptation experiment. This document summarises the opportunities for learning demonstrated by the evidence. It is not a claim that the student personally implemented every stage or independently acquired every listed skill. Individual achievement must be confirmed through genuine review, explanation and accurate disclosure of assistance.

## 2. Theoretical observations

**Pretrained models and transfer learning.** An existing instruction-tuned model can be adapted rather than retrained from scratch. SmolLM2-360M-Instruct supplied general language capability but did not know the fictional retailer's policies reliably. Prior representations are useful, yet they do not constitute a verified knowledge source.

**Parameter-efficient fine-tuning.** LoRA decomposes trainable weight updates into smaller matrices (Hu et al., 2022). The run optimised 819,200 parameters out of 362,640,320 adapted parameters, or approximately 0.2259%. All original parameters were frozen. This reduces the trainable parameter burden without removing the need to load and execute the base model. The experiment does not prove that this rank or target choice is optimal.

**QLoRA distinction.** QLoRA combines low-rank adaptation with a quantised frozen base (Dettmers et al., 2023). It is a theoretical comparison in this lab: the completed training used FP32 conventional LoRA on CPU, not QLoRA.

**Tokenisation and supervision.** The chat template provides system, user and assistant roles. Completion-only loss masking excludes prompt and padding positions from the loss while preserving genuine assistant EOS tokens. An input token can remain useful context without being supervised. Correctly handling shared EOS/PAD token identifiers is important for training and response termination.

**Optimisation.** Gradient accumulation combines contributions from successive examples before an update, making an effective batch of two practical with batch size one. The 50 optimiser updates across two epochs and recorded finite gradient norms support successful controlled optimisation. The single-example gradient test made zero updates and was not a separate training run.

## 3. Numerical prediction versus application performance

Validation loss decreased from 2.068583 to 1.761346 and mean validation token accuracy increased from 59.8104% to 62.9368%. Derived perplexity decreased from 7.913602 to 5.820265. These metrics concern prediction of expected completion tokens; they do not measure factual answer correctness.

The recorded combined quality score improved from 5.6667 to 6.4333 out of ten, yet factual correctness improved only from 0.3667 to 0.4000 out of two. The unsupported claim rate increased from 80.00% to 83.33%, and appropriate handling of unknown information fell from 18.75% to 6.25%. These results demonstrate the need to assess different aspects of language model performance separately. The subjective quality scores remain provisional because of the R044 assessment inconsistency described below.

[Validation history](../results/validation_performance_history.csv) · [Quality criteria](../results/quality_criteria_comparison.csv) · [Unsupported claims](../results/unsupported_claim_analysis.csv)

## 4. Qualitative observations and evaluation skills

The fine-tuned Q009 response correctly confirms both new and refurbished laptops in alternative wording. The exact-match score remained zero because the wording differs from the reference. Q008 retained an incorrect New York location, and Q023 retained an incorrect twelve-month warranty. Q049 and Q073 demonstrate how apparently direct answers may be less responsible than a referral to the store when policies are unspecified.

This comparison illustrates why factual verification and uncertainty handling must be distinguished from fluency, relevance and conciseness. A good response must communicate the required facts without adding unsupported information. A combined rubric score is a useful descriptive measure but can obscure serious factual failures. The review template concealed model identity initially, but subjective judgement and possible assistance must be disclosed and no independent reviewer agreement was measured.

The current archived assessment record R044 (original response to Q009) contains an inconsistency: its note states that the response starts with the correct answer, but the preserved response contains a generic capability disclaimer and ends mid-sentence without confirming the products sold. The record currently scores 6/10, including 2/2 for completeness. It requires reassessment by the actual reviewer. All quality scores in this document reproduce the current archived results and are provisional with respect to that review. No scores or experimental files have been silently changed. If the reviewer changes the assessment, regenerate the dependent tables, charts, summaries, inventories and archives, and update all affected notebook and documentation statements. No further training is needed for an assessment-only correction.

[Paired responses](../results/paired_model_response_comparison.csv) · [Validated assessment](../results/validated_human_evaluation_results.csv)

## 5. Reproducibility and professional practice

The adapter was saved separately, reconstructed on the same pinned base revision and tested without further training. The 128 saved tensors matched exactly; all 30 tokeniser prompt comparisons passed; five next-token tests and five generated responses reproduced exactly. The result demonstrates tested inference reproducibility, not correctness: a wrong answer may be reproducibly wrong. Cross-platform equivalence and exact continuation from optimiser state were not established.

Verified archives, SHA-256 inventories and version control help preserve the connection between implementation and evidence. The final archive has 73 files and 72 inventory entries. All 26 recorded final consistency checks passed and the local check confirmed all 72 hashes. These measures support traceability but cannot replace judgement about methodology or assessment quality.

[Restoration summary](../results/model_restoration_summary.csv) · [Final consistency checks](../results/final_experimental_validation.csv) · [Final file inventory](../results/final_experimental_file_inventory.csv)

## 6. Learning outcomes mapped to evidence

| Learning area | Supporting evidence | What the student should be able to explain |
|---|---|---|
| Transfer learning | [Model architecture](../results/base_model_architecture.csv) | Why adapt an existing model rather than train from scratch? |
| LoRA mathematics | [Parameter summary](../results/lora_parameter_summary.csv) | How rank and projection sizes determine the trainable count |
| Resource management | [CPU environment](../screenshots/05_Revised_Computational_Environment.png) | Why conventional LoRA was chosen instead of GPU QLoRA |
| Dataset engineering | [Dataset verification](../results/dataset_quality_verification.csv) | Difference between schema checks and fact consistency |
| Generalisation | [Separation checks](../results/dataset_separation_verification.csv) | Why held-out wording is not unseen knowledge |
| Supervised objective | [Masking checks](../results/completion_loss_masking.csv) | Why prompts are ignored in loss and EOS preserved |
| Optimisation | [Training logs](../results/training_optimisation_logs.csv) | Distinguish a forward/backward test from an optimiser update |
| Quantitative evaluation | [Validation history](../results/validation_performance_history.csv) | Why lower loss does not guarantee factual accuracy |
| Qualitative evaluation | [Paired response scores](../results/paired_response_quality_scores.csv) | Why rubric scores and exact match have limitations |
| Uncertainty | [Unsupported claims](../results/unsupported_claim_analysis.csv) | Why lack of information is not denial of a service |
| Persistence | [Parameter equivalence](../results/adapter_parameter_equivalence.csv) | Why adapter restoration still requires the base model |
| Reproducibility | [Generation equivalence](../results/restored_model_generation_equivalence.csv) | Difference between reproducing output and verifying truth |
| Troubleshooting | [TorchAO resolution](../screenshots/35b_TorchAO_Compatibility_Resolution.png) | How optional dependencies can prevent model setup |
| Evidence integrity | [Final inventory](../results/final_experimental_file_inventory.csv) | What file checksums can and cannot demonstrate |

## 7. Connection with the other laboratories

Lab 01 addressed traditional sentiment classification, preprocessing and predictive evaluation. Lab 02 explored prompt-based product design and application requirements. Lab 03 developed a small causal Transformer from scratch. Lab 04 builds on those concepts by adapting a pretrained model with LoRA and examining generated answers. The factual errors in this run motivate Lab 05's retrieval-augmented generation approach: retrieval can supply relevant verified external information at inference time (Lewis et al., 2020), but the quality of retrieved documents and generated answers still requires evaluation. No RAG comparison was conducted within Lab 04.

## 8. Responsible AI and future development

A retail assistant that makes unsupported claims about warranties, returns or payment methods may create misleading expectations. This model is not production-ready. A future design could use a larger verified dataset, a stronger uncertainty policy, independent reviewers, repeated seeds, controlled rank/model comparisons and a retrieval-grounded source with human escalation. The final test data should not be used to tune hyperparameters. Proposed safeguards are recommendations, not implemented features in this lab.

## 9. Individual Student Reflection and Contribution

### 9.1 Individual Contribution

My individual contribution to this practical included
reviewing the experimental methodology, examining the
domain-specific dataset, understanding the model
configuration and interpreting the recorded training
and evaluation results.

I examined the differences between the original and
fine-tuned language models and reviewed the supporting
experimental evidence, including performance graphs,
generated responses and model restoration results.

AI-assisted guidance and external technical support
were received during experimental planning, dataset
development, implementation, troubleshooting, analysis
and documentation preparation.

### 9.2 Understanding Technical Concepts

One of the concepts I found most challenging was
understanding how LoRA can modify the behaviour of
a pretrained language model without directly updating
its original parameters.

Reviewing the model architecture and adaptation
parameter calculations helped me understand that
LoRA introduces smaller trainable matrices into
selected attention projection modules.

In this experiment, only 819,200 additional parameters
were optimised, while the original 361,821,120 model
parameters remained frozen.

Another important concept was completion-only loss.
This approach focuses the supervised learning
objective on the expected assistant responses rather
than directly supervising the system instructions
and customer questions.

### 9.3 Reflection on Experimental Results

The experimental findings demonstrated that successful
fine-tuning does not necessarily produce reliable
domain-specific responses.

For example, the response to Q008 continued to identify
New York City as the store location instead of Colombo,
Sri Lanka.

The response to Q023 also continued to provide an
incorrect warranty period of twelve months instead
of the expected three months.

However, the fine-tuned response to Q009 demonstrated
an improvement by directly confirming that both new
and refurbished laptops were available.

These examples helped illustrate why validation loss,
token accuracy and response quality should be examined
separately from factual correctness.

The deterioration identified in Q073 also demonstrates
that fine-tuning can introduce regressions even when
overall performance measurements improve.

### 9.4 Understanding Experimental Reproducibility

The model restoration results demonstrated the
importance of preserving trained adaptation parameters,
tokeniser configurations and experimental settings.

The restoration procedure reproduced all 128 adapter
tensors and five selected generated responses without
performing additional training.

However, reproducing an incorrect response does not
make that response factually correct.

This distinction helped clarify the difference
between experimental reproducibility and practical
application reliability.

### 9.5 Future Experimental Improvements

If I were to extend this experiment, I would investigate
a larger and more diverse training dataset, alternative
LoRA configurations and additional training strategies.

I would maintain consistent experimental conditions
when comparing different configurations and use the
validation dataset to guide model selection.

The independent test dataset would remain excluded
from configuration selection and parameter optimisation.

I would also investigate Retrieval-Augmented Generation
as a potential approach for providing verified business
information during response generation.

### 9.6 Personal Learning Outcome

Overall, this practical demonstrates that language
model development requires more than successful
implementation and model training.

Dataset quality, computational resource management,
evaluation methodology, factual verification,
reproducibility and responsible AI considerations
are equally important.

The experimental findings have provided a foundation
for developing my understanding of parameter-efficient
fine-tuning and the challenges associated with adapting
generative AI models for specialised applications.

### 9.7 Academic Integrity and Assistance Disclosure

AI-assisted guidance and external technical and
documentation support were used during this practical.

The student's individual contribution and the actual
extent of assistance received, including any assistance
with response assessment and scoring, must be accurately
represented in the accompanying Generative AI Declaration.

The recorded assessment results remain subject to
reviewer confirmation, including the identified
inconsistency associated with review record R044
and question Q009.

The personal reflections in this document and notebook
Sections 12.23, 13.18 and 14.20 should accurately
represent the student's own understanding and
actual participation.

## 10. Conclusion

The activity provides evidence of feasible conventional LoRA adaptation, successful completion prediction optimisation and reproducible inference restoration. The persistent factual failures and regression in uncertainty handling are equally important outcomes. Learning is demonstrated by the ability to explain these results, challenge the limitations and identify appropriate next steps, not by successful execution alone.

References: [Hu et al. (2022)](https://arxiv.org/abs/2106.09685), [Dettmers et al. (2023)](https://arxiv.org/abs/2305.14314), [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401). See the [notebook](../notebooks/Lab_04_LLM_Fine_Tuning.ipynb) for the full reference list and personal reflection sections.
