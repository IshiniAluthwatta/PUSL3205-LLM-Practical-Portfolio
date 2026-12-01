# 05 – Challenges and Learning Outcomes

## Observed challenges and technical evidence

| Challenge | Evidence and implications |
|---|---|
| Local inference performance | An early standalone English diagnostic took 57.569 seconds, whereas a later warm diagnostic took 0.503 seconds. The models were observed running on the CPU. These tests indicate that runtime conditions can affect latency; they do not constitute a controlled before-and-after RAG benchmark. |
| Incorrect output language | When asked to translate “Hello” into Sinhala, Llama 3.2 3B returned a Tamil greeting. This demonstrates that specifying a response language does not guarantee compliance. |
| Repetitive and incomplete answers | Sinhala responses contained repeated or malformed text in both direct and translated modes. The Tamil direct functional test produced an incomplete explanation. Model language capability and the configured output budget are possible contributors; their individual effects were not isolated. |
| Query translation errors | Some Sinhala-to-English translations changed the meaning of the original question or repeated instructions from the translation prompt. Such errors can cause retrieval of unrelated passages even when the embedding model works correctly. |
| Retrieval versus generation | Sinhala direct retrieval achieved 87.5% Recall@5 but only 10% mean human-assessed correctness across all ten cases. Finding a designated source page does not guarantee a useful answer. |
| Factual errors and hallucinations | The English baseline incorrectly identified FAISS instead of ChromaDB. The Tamil direct examination-room response invented the room identifier E1. Successful execution is therefore not equivalent to factual reliability. |
| Unicode display in Excel | Opening the raw UTF-8 CSV directly in Excel initially produced corrupted-looking Sinhala and Tamil characters. A separate human-review copy was saved with a UTF-8 BOM for compatibility. The original experimental text and measurements were preserved. |
| Dependency maintenance | A non-blocking deprecation warning appeared for `langchain-community` during PDF ingestion. Future maintenance should consider a supported standalone loader or equivalent extraction method. |
| Duplicate indexing | The earlier code did not supply stable IDs. A later correction derived deterministic SHA-256 IDs from the source filename, page, chunk position and text. Two consecutive ingestions of the same five PDFs each generated and stored 127 chunks. No count growth was observed. Modified-file replacement and deletion remain unverified. |

Supporting evidence: [model diagnostic](../screenshots/08a_Multilingual_Model_Performance_and_Language_Limitation.png), [Sinhala direct test](../screenshots/08_Sinhala_RAG_Response.png), [Tamil direct test](../screenshots/09_Tamil_RAG_Response.png), [translated retrieval test](../screenshots/10_Translation_Assisted_Retrieval.png), [comparative results](../results/comparative_results.csv), [human evaluation metrics](../results/human_evaluation_metrics.csv) and [repeat-ingestion verification](../screenshots/16_Duplicate_Indexing_Verification.png).

## Interpretation and possible improvements

The results illustrate the difference between the language capabilities of a multilingual embedding model and those of a small generation model. The embedding model can retrieve relevant English passages for a Sinhala or Tamil query even if the language model cannot turn those passages into a coherent answer in the requested language. Sinhala direct retrieval matched the English baseline Recall@5 of 87.5%, whereas Sinhala translation-assisted retrieval reached only 37.5%. This is a 50-percentage-point difference in favour of direct retrieval in this sample. In contrast, Tamil translation-assisted retrieval improved Recall@5 from 75% to 87.5%, although its mean reciprocal rank decreased from 0.5042 to 0.4875. Translation is therefore not uniformly beneficial across languages.

Across 50 experimental runs, the submitted human review recorded 12 fully correct answers, one partially correct answer and 37 incorrect answers. The overall mean correctness score was 25%, while correct abstention was observed in two of ten unanswerable cases. These outcomes show why a reliable academic assistant should be evaluated for factual support, language quality and uncertainty handling in addition to retrieval performance. The supplied scores are retained; the reviewer identity, linguistic competence and scoring decisions still require student confirmation.

Possible future improvements include comparing a generation model with stronger Sinhala and Tamil capabilities, independently assessing query translation, checking answer language, enforcing evidence-supported citations and providing an explicit insufficient-information response. A larger set of matched questions and independent multilingual reviewers would improve the evaluation. Multiple runs under comparable model-loading conditions would also help distinguish caching and startup overhead from generation performance. These are proposed improvements, not claims of completed experiments.

The original comparison used four PDFs and 91 chunks. The later dynamic-upload and duplicate-indexing tests used five PDFs and 127 chunks. The later tests are separate from the recorded 50-case comparison and should not be described as a new evaluation of that original dataset.

Retrieved documents should be treated as untrusted data rather than instructions for the assistant. A local deployment reduces some external data transfers but does not automatically ensure privacy or security. Confidential university materials, personal information, credentials and generated databases should not be published without appropriate permission.

## Individual learning outcomes – sample reflection

### 1. Document ingestion, chunking and source metadata

The practical demonstrates how PDF documents can be converted into text and prepared for retrieval. Instead of sending entire documents to a language model, the application splits their extracted text into smaller passages. The implementation uses a recursive character splitter with a chunk size of 1,000 characters and an overlap of 200 characters. Overlap can help preserve information near chunk boundaries, although it also increases the amount of repeated text in the index.

Source filenames and page numbers are retained as metadata. This allows retrieved passages to be associated with their original documents and supports traceable answer citations. The initial ingestion processed four PDFs containing 64 pages and produced 91 non-empty chunks. A later upload of `Week 1.pdf` demonstrated that the collection could be extended without retraining the language model.

**Reflective takeaway:** The important lesson from the ingestion activity is that document preparation is part of the quality of a RAG system, not merely a setup task. The successful addition of Week 1.pdf illustrates the benefit of separating the knowledge base from the model parameters. The document collection can change without retraining the model, but the index and its metadata must remain consistent if the answers are to be traceable.

### 2. Embeddings and persistent vector retrieval

Embeddings represent textual meaning numerically so that a retrieval system can compare a question with stored document chunks. In this application, Qwen3 Embedding 0.6B produced vectors with 1,024 dimensions, and ChromaDB provided persistent vector storage. This makes it possible to retrieve existing document information across application sessions rather than rebuilding the entire index for every question.

The retrieval count was set to five chunks. A larger retrieval count may provide more supporting information, but it can also introduce unrelated text and increase processing cost. A small retrieval count can omit relevant evidence. Recall@5 measures coverage of the designated relevant pages within the first five retrieved chunks, while MRR reflects how early the first relevant page appears. Neither metric independently measures answer correctness.

**Reflective takeaway:** The English answer about the embedding model cited Lab sheet 5.pdf, page 2. This example illustrates how metadata helps a reader check an answer against its source. In contrast, the incorrect FAISS answer shows that a semantically similar passage can still be unsuitable for a specific question. Retrieval evaluation must therefore consider the relevance of individual passages as well as the final answer.

### 3. Troubleshooting and technical validation

An example of technical troubleshooting is the response-generation issue encountered during Sinhala testing. The application initially appeared to remain in its processing state. Standalone model diagnostics established that the model was capable of producing responses but could select the wrong language. The subsequent configuration used a 4,096-token context, a maximum of 128 generated tokens for answers, 64 for translation, temperature zero, a 15-minute keep-alive and a 120-second HTTP client timeout. These settings provide greater control, but they do not guarantee accurate language output or a strict total execution deadline.

Another example is the duplicate-indexing correction. Stable identifiers were introduced and tested by repeating ingestion of the same five documents. Both executions reported 127 stored chunks. This provides evidence that unchanged inputs did not increase the stored record count in the tested index. It does not establish that edited or deleted files are handled correctly, or that all retrieval results remained identical.

**Reflective takeaway:** The strongest troubleshooting approach is to isolate components and test them separately before changing the entire application. The standalone Ollama diagnostics distinguished a generation-language problem from an application startup failure. The duplicate-indexing test also used a measurable acceptance condition: the second ingestion should not increase the stored chunk count. These examples show the importance of validating a targeted correction rather than assuming it works because the code runs.

### 4. Multilingual evaluation and answer reliability

The evaluation highlights four distinct quality dimensions. Translation fidelity concerns whether a translated query preserves its original meaning. Retrieval relevance concerns whether useful evidence is retrieved. Answer correctness concerns whether the generated response accurately addresses the question. Abstention concerns whether the system avoids unsupported answers when the information is unavailable.

These measures cannot be substituted for one another. For example, the Sinhala direct condition retrieved relevant pages effectively but produced poor answers. The Sinhala translation-assisted condition additionally suffered from query drift. The English baseline also made a factual error by identifying FAISS instead of the specified ChromaDB. These examples demonstrate that both retrieval and generation require separate assessment.

**Reflective takeaway:** The Sinhala direct response to the RAG definition question contained repetitive and malformed language, so returning an answer in the expected script was not sufficient evidence of correctness. Likewise, the English cafeteria question was answered with an appropriate statement of insufficient information, while the Tamil examination-room response invented an identifier. A meaningful assessment needs to distinguish supported answers, partially correct answers, incorrect answers and appropriate abstention.

### 5. Limitations and future investigation

A major observed limitation is the generation model's inconsistent Sinhala and Tamil performance. The experiment used a single local embedding model and a single generation model, a small matched dataset, and one recorded run for each question and mode. The results are useful for identifying failure patterns, but they are insufficient for broad claims about all multilingual RAG systems.

A future investigation could keep the document collection, chunking settings and retrieval count constant while comparing generation or translation models. Human reviewers with appropriate language competence could independently assess translation accuracy, factual correctness and source support. Testing document replacement, deletion and repeated retrieval after index updates would also improve the application validation. No improvement should be reported as successful until it has been implemented and evaluated.

**Reflective takeaway:** The most important limitation for a university assistant is the gap between retrieval success and trustworthy multilingual answers. A feasible follow-up experiment would hold the indexed documents and top-five retrieval results constant, compare two generation models, and have competent speakers independently rate the same responses for correctness, language quality and evidence support. This would help isolate the generation component from the retrieval component.

## Individual contribution and responsible AI use

### Individual contribution and practical evidence

The practical portfolio contains an implemented PDF ingestion pipeline, persistent ChromaDB storage, a multilingual retrieval module, a Streamlit chat interface, a standalone command-line interface and a comparative evaluation script. The original five-module implementation was supplied for technical review as student work. Subsequent technical assistance included naming corrections, path handling, prompt and model configuration adjustments, a duplicate-indexing correction and guidance on validating the command-line interface. The practical evidence records the execution of these components, including the original 50-case experiment and the later repeat-ingestion test.

The available technical records establish what was implemented and tested, but they do not independently establish which person performed every action or authored every line of code. Individual credit should therefore be assigned only to work the student can verify and explain. The original implementation, later review changes and experimental records should be retained to support this distinction.

### Group activity

The advanced activity was approached using the Group 05 multilingual university RAG topic. This choice was based on the previously reported Group 05 allocation and the absence of a different allocation. The comparative study evaluates English, Sinhala and Tamil queries using direct multilingual retrieval and translation-assisted retrieval. No separate record of group meetings, individual group-member responsibilities or lecturer confirmation of the allocation has been established in the available evidence. The document therefore describes the technical activity without attributing unverified group contributions.

### Human evaluation

The completed human-review CSV contains correctness and citation-support scores for all 50 cases and abstention scores for the ten unanswerable cases. The original generated responses and automatic measurements were preserved in a separate file. The supplied scores were used to calculate the reported aggregate human metrics. Review consistency is important, particularly for answers containing correct technical keywords alongside malformed language and for citation-support scores assigned to correct abstentions. The identities and language qualifications of the reviewers have not been established in the available records; the scores should be interpreted as the supplied human assessment rather than an independently verified multilingual expert evaluation.

### Technical and AI assistance

ChatGPT was used for technical planning, interpretation of the laboratory instructions, setup and diagnostic scripts, code examples and review, suggested code corrections, preparation of the multilingual evaluation question bank, calculation and interpretation of metrics, and drafting and updating the documentation. External technical support also assisted with environment setup, application checks and repository preparation. 

## Course sources

- PUSL3205, *Lab sheet 5.pdf*, PDF pages 1–6: practical and advanced group requirements.
- PUSL3205, *Week 5.pdf*, PDF page 7: definition and four stages of RAG.
- PUSL3205, *Lab sheet 6.pdf*, PDF pages 1 and 3: calculator and memory exercises used as evaluation evidence.
- PUSL3205, *Enchanced Assessment Brief 26-27 (2).pdf*, PDF pages 9–11 and 13–15: practical submission and assistance conditions. The locally supplied file includes the module code at the beginning of its filename.
- PUSL3205, *Week 1.pdf*, PDF page 4: cited in the later upload-test response; confirm the original passage before finalising the reference.

The source list identifies the supplied module documents by their actual filenames and PDF page numbers. Publication dates, individual authorship and access dates are not asserted where they have not been verified. Technical references and code-source acknowledgements should reflect the resources actually used; the assistance described above is disclosed separately from the course-source list.
