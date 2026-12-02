# Final Reflection – PUSL3205

**Student:** Ishini Aluthwatta  
**Assessment:** P1 – Individual Practical Portfolio, 2026/2027

## 1. Development across the six laboratories

The practical sequence moves from predicting labels with traditional machine learning to integrating language models with external tools. Across these activities, a consistent theme is that successful execution is different from a reliable result. The evidence provides several examples of why data preparation, controlled evaluation and independent verification are essential.

### Lab 01 – Sentiment analysis

The sentiment classifier used 2,972 unique reviews after removing 28 duplicates from the original 3,000 records. Logistic Regression with Bag-of-Words features achieved 83.19% accuracy on 595 test reviews, correctly classifying 495. Five of seven additional predictions passed. The failures involving negation and sarcasm illustrate why frequency-based representations can struggle with meaning that depends on word order and context. A useful next experiment would compare n-grams and TF-IDF using the same data split, rather than assuming that a more complex model is automatically better.

### Lab 02 – AI in everyday challenges

The CampusFlow AI concept addressed the Busy Student scenario through task management, study planning and prioritisation. LLM-assisted ideation, MoSCoW analysis and scheduling simulations helped define and refine features. The normal-workload scenario initially passed only partially; subsequent prompting improved break allocation and conflict identification, but some timetable conflicts remained unresolved. The three visual boards describe a concept, not an implemented application. The principle that the LLM recommends, software validates and the student approves became especially relevant in Lab 06.

### Lab 03 – Tiny Transformer

The character-level Transformer used 1,000 TinyStories records with a 900/100 story-level split and a training-only vocabulary. Three model configurations were compared. The deeper model achieved validation perplexity 4.2531 compared with 4.7271 for the baseline, while increasing parameter count and computation. More attention heads alone did not improve the measured result. Generated stories remained limited in spelling and coherence, demonstrating that lower prediction loss does not necessarily mean better natural-language output. The checkpoint restoration tests established prediction equivalence on selected batches; three verification CSVs were reconstructed from screenshots after storage loss, not from new experiments.

### Lab 04 – Fine-tuning

Resource limitations led to conventional CPU LoRA rather than QLoRA. The SmolLM2-360M-Instruct experiment adapted 819,200 parameters using fictional TechPoint Computers data. Validation loss decreased from 2.0686 to 1.7613. The mean response rubric score rose from 56.67% to 64.33%, but unsupported claims increased from 80% to 83.33% and appropriate unknown-information handling declined. These results show that adaptation can improve some properties while degrading others. The archived R044 scoring inconsistency remains subject to reviewer correction, and the held-out questions concern alternate wording of known facts rather than unseen facts.

### Lab 05 – Retrieval-augmented generation

The RAG implementation used local embeddings, ChromaDB, document metadata and a generation model. Fifty runs across 30 questions completed without recorded execution errors. English and direct Sinhala retrieval both reached 87.5% page-level Recall@5, but the supplied human review indicated only 25% mean correctness overall. Translation-assisted retrieval reduced Sinhala recall to 37.5%, whereas Tamil recall improved from 75% to 87.5%. These comparisons show that retrieval relevance, translation fidelity, answer correctness and citation support need separate evaluation. Repeated ingestion of unchanged five-document inputs maintained 127 chunks; edited or deleted document handling remains unverified.

### Lab 06 – Tool-using AI agents

This activity connected desktop tools, SQLite memory, the previous RAG pipeline and Google services. The final n8n assistant routes calendar and general requests and uses deterministic parsing and approval for administrative writes. The documented demonstrations include all eight requested capabilities. An earlier wrong calendar end time exposed the need to verify actual tool results instead of trusting model text. The final regression was not clean: six tests passed, four partially passed and two failed. Unnecessary student-record reads during memory requests, inconsistent RAG page citation and failed availability validation remain important limitations. The administrative workflow demonstrates the value of explicit approval and readback, but is not a production authorisation system.

## 2. Connections between the activities

The classifier and Transformer exercises establish the difference between prediction performance and language understanding. Fine-tuning illustrates how numerical optimisation can coexist with factual errors. Retrieval adds external evidence but requires source validation. Agents add the further responsibility of controlling side effects. Together, these activities suggest a layered approach: prepare data carefully, measure the relevant outcome, ground the answer where possible, validate tool parameters and results, and request human approval before consequential changes.

## 3. Evaluation and future work

The reported experiments are limited by small samples, single configurations or seeds, subjective response scoring and incomplete regression coverage. Future investigations could compare models under controlled conditions, use separate test sets and independent reviewers, verify citations against exact retrieved passages, enforce deterministic tool selection and strengthen calendar timestamp handling. External integrations also need authentication, restricted permissions, audit logs and protection of personal data. These are proposed improvements, not completed work.

## 4. Responsible AI and individual contribution

The repository documents AI-assisted product ideation, code and workflow development, troubleshooting, review and documentation support. The exact use of these tools and any external assistance must be confirmed by the student and disclosed in the assessment's official AI declaration. Generated suggestions and text require human verification; screenshots establish particular observed executions rather than proof of every possible path. The student should add their own specific account of what they implemented, tested, understood and found difficult, and verify all cited evidence before submission.

## 5. Conclusion

The portfolio illustrates a progression from classification to language generation, adaptation, retrieval and action. The main technical lesson is that confidence in a system should come from its actual measured behaviour and traceable evidence, not from fluent model output. A reliable assistant requires careful testing, appropriate limits and transparent handling of uncertainty.

## Evidence sources

- [Lab 01](Lab-01-Sentiment-Analysis/README.md)
- [Lab 02](Lab-02-AI-Everyday-Challenges/README.md)
- [Lab 03](Lab-03-Tiny-Transformer/README.md)
- [Lab 04](Lab-04-LLM-Fine-Tuning/README.md)
- [Lab 05](Lab-05-RAG-Architecture/README.md)
- [Lab 06](Lab-06-AI-Agents/README.md)
