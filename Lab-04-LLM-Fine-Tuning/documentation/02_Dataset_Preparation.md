# Dataset Preparation

**Module:** PUSL3205 – Large Language Models and Generative AI

**Laboratory:** Lab 04 – Fine-Tuning an LLM Using LoRA/QLoRA

**Academic year:** 2026/2027

## 1. Domain and dataset provenance

TechPoint Computers is a fictional computer retailer. Its synthetic question-and-answer dataset was developed for this experiment with AI-assisted and external support. It contains no intended real customer records, and its policies must not be presented as verified real-world commercial information. A bounded fictional knowledge source makes expected answers explicit and allows comparison of the original model's behaviour with the adapted model. The initially prepared dataset was revised for business-information consistency before training; the corrected master file is preserved.

## 2. Schema and category design

| Column | Meaning |
|---|---|
| id | Unique question record identifier |
| category | Knowledge category |
| question | Customer enquiry |
| answer | Reference completion |
| split | train, validation or test |

Each of the ten categories contains eight records: five train, one validation and two test. The [master CSV](../datasets/techpoint_qa_dataset.csv) is the authoritative source; the following examples describe selected reference information, not real policies.

| Category | Example specified information or uncertainty |
|---|---|
| Business operations | 9 AM–6 PM Monday–Saturday; closed Sunday; Colombo, Sri Lanka; exact address and phone not specified |
| Products and accessories | New and refurbished laptops, desktops, monitors; specific stock and OS details require confirmation |
| Warranty policies | Refurbished laptops three months; new laptops twelve months; accessories six months unless otherwise specified; accidental/liquid damage terms unspecified |
| Repair services | LKR 1,500 diagnostic fee waived if quoted repair proceeds; standard turnaround not specified |
| Payment methods | Cash, bank transfers and debit/credit cards; PayPal, instalments and mobile-wallet availability not specified |
| Delivery and collection | Domestic standard delivery two to five working days; store collection available; delivery fees unspecified |
| Returns and replacements | Defective product report within seven calendar days for an initial replacement assessment; unwanted-item return terms and refund time unspecified |
| Technical support | Customers responsible for backing up data before repair; diagnostics, repairs and upgrades offered |
| Customer service procedures | Thirty-day warranty for the repaired issue; complaint procedure and repair tracking process unspecified |
| Unknown information handling | International delivery, laptop rental, corporate maintenance and other undocumented services require confirmation |

A missing policy is different from a prohibited or unavailable service. Reference answers deliberately acknowledge unknown information rather than invent a negative or affirmative claim.

## 3. Allocation and validation

| category | train | validation | test |
| --- | --- | --- | --- |
| Business operations | 5 | 1 | 2 |
| Products and accessories | 5 | 1 | 2 |
| Warranty policies | 5 | 1 | 2 |
| Repair services | 5 | 1 | 2 |
| Payment methods | 5 | 1 | 2 |
| Delivery and collection | 5 | 1 | 2 |
| Returns and replacements | 5 | 1 | 2 |
| Technical support | 5 | 1 | 2 |
| Customer service procedures | 5 | 1 | 2 |
| Unknown information handling | 5 | 1 | 2 |

![Category distribution](../results/dataset_category_distribution.png)

The training set (50 records) supplies optimiser examples. The validation set (10 records) monitors prediction performance without weight updates. The test set (20 records) is held out of supervised training. The final response comparison includes ten training probes and twenty test questions, and excludes the validation questions.

The structural verification tested required columns, record count, missing values, duplicate IDs, duplicate questions, permitted splits, permitted categories, per-split totals and category distribution. All eleven checks passed. This does not prove semantic correctness. A consistency review of the reference answers is still important.

[Training subset](../datasets/train_dataset.csv) · [Validation subset](../datasets/validation_dataset.csv) · [Test subset](../datasets/test_dataset.csv) · [Quality checks](../results/dataset_quality_verification.csv)

## 4. Separation and semantic limitations

| Comparison | ID Overlap | Question Overlap | Shared Unique Answers | Status |
| --- | --- | --- | --- | --- |
| Train vs Validation | 0 | 0 | 10 | Pass |
| Train vs Test | 0 | 0 | 20 | Pass |
| Validation vs Test | 0 | 0 | 1 | Pass |

All 80 questions are distinct under the recorded exact comparison. There are 50 unique reference answers. All ten validation and twenty test answers occur in training, and one unique answer is shared between validation and test. The task therefore evaluates alternative formulations of established information. It is not a novel-facts test, and no claim of complete semantic independence is justified.

The question similarity analysis checked 30 evaluation questions against the training questions using a threshold of 0.85. The mean closest-match similarity was 0.512, with maximum 0.7692; no record exceeded the threshold. For example, Q008 asks for the city of the shop and matches the subject matter of training Q004. A lexical similarity threshold cannot establish semantic independence or eliminate answer overlap. The known-answer overlap is intentional for the defined experiment and must be disclosed.

[Separation checks](../results/dataset_separation_verification.csv) · [Similarity analysis](../results/question_similarity_analysis.csv)

## 5. Conversation construction

The same system message is used for baseline, supervised training and comparative inference:

> You are a customer support assistant for TechPoint Computers. Answer customer questions clearly and concisely. If information is unknown, state that it is unavailable and recommend contacting the store for confirmation.

The prompt consists of system and user messages; the completion is the assistant reference answer. For example, Q001 asks the opening time and its reference completion specifies 9 AM Monday to Saturday. Inference uses the same chat template but does not include the reference completion. The development DatasetDict contained 50 training and 10 validation prompt-completion records. The independent test set was excluded.

[Conversation template](../screenshots/22_Conversation_Template_Verification.png) · [Hugging Face dataset preparation](../screenshots/27_Hugging_Face_Dataset_Preparation.png)

## 6. Token length and label preparation

The development-token analysis covered 60 records. Mean prompt length was 61.32 tokens; mean completion length 19.53; mean full sequence length 80.85. The full sequences ranged from 71 to 95 tokens. All 60 prompt prefixes matched the corresponding complete conversation. A maximum sequence length of 128 was selected, with zero observed truncated development sequences. It is shorter than the model context limit of 8192 because the task involves brief question-and-answer records and CPU resources are limited.

![Development sequence lengths](../results/token_sequence_length_distribution.png)

The assistant completion alone is supervised; prompt and padding labels are ignored while genuine EOS remains supervised. This is particularly important because PAD and EOS share token ID 2. All 60 records passed completion masking checks; the mixed-length padding test verified that the padding positions were excluded without losing genuine EOS. The model's own causal shift is responsible for next-token prediction.

[Token length analysis](../results/token_sequence_length_analysis.csv) · [Completion label checks](../results/completion_loss_masking.csv)

## 7. Data integrity and version preservation

The master dataset contains 14,926 bytes in the archived corrected version. Its recorded SHA-256 is `4e6caa46963e10153f4d0d6816e08db28a09d946400daf7862414d13c57f4032`. The interim archive preserved the master, three subset CSVs and validation evidence. The dataset file inventory records the original file sizes and checksums. The final consistency test verified that saved subsets match the master, and the local final inventory checks passed for all 72 entries.

[Dataset inventory](../results/dataset_file_inventory.csv) · [Final inventory](../results/final_experimental_file_inventory.csv) · [Dataset backup evidence](../screenshots/18_Interim_Dataset_Backup_Verification.png)

## 8. Limitations and improvement opportunities

A small synthetic corpus with five training examples per category offers limited linguistic variety and may not adequately distinguish closely related policies or uncertainty states. The experiment assesses only one fixed split and does not establish unseen-fact generalisation, real-customer usability or privacy compliance for real datasets. Future experiments could include a larger verified knowledge source, adversarial paraphrases, contradictory-policy checks, explicitly unknown examples, multi-turn conversations and independently reviewed test questions. A separate unseen-fact or retrieval-grounding evaluation would be necessary for different generalisation claims. Model selection should use validation data rather than tuning on the final test questions.

See the [notebook](../notebooks/Lab_04_LLM_Fine_Tuning.ipynb) Sections 3, 4 and 7 for the recorded procedures. The student's own role in dataset development and review must be accurately disclosed.
