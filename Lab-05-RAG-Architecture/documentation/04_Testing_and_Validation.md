# 04 – Testing and Validation

## Observed functional checks

| Test | Actual outcome | Status |
|---|---|---|
| Environment and imports | Python 3.12.10; no broken requirements; imports successful | Pass |
| Infrastructure diagnostic | 1,024-dimensional embedding; sample retrieval; READY | Pass |
| Initial ingestion | 91 chunks from four documents | Pass |
| Streamlit launch | UI displayed with controls | Pass |
| English RAG definition | Correct definition; cited Week 5 PDF page 7 contains supporting text | Pass for tested response |
| Sinhala direct | Repetitive, meaningless output | Fail |
| Tamil direct | Incomplete explanation | Partial |
| Sinhala translated | Incorrect output | Fail |
| Missing cafeteria price | Explicit insufficient-information response | Pass |
| Dynamic upload | Week 1 PDF visible; correct NLP definition citing PDF page 4 | Demonstrated; expanded retrieval trace not captured |
| Batch evaluation | 50/50 completed; no recorded execution error | Execution pass, not answer accuracy pass |
| Source syntax | Five modules compiled at time of Screenshot 14 | Pass at that stage |
| Standalone CLI | Qwen3 Embedding 0.6B answer with source | Pass for tested input |
| Repeat ingestion | Five PDFs; 127 generated and stored chunks on both runs | Pass for unchanged-input count verification |
| Automated unit suite | No final test-run output supplied | Not verified |

The source text of Week 1 PDF page 4 supports the NLP definition. Screenshot 12 shows the added file and cited answer, but the actual retrieved source list was collapsed. The original comparative run predates the upload. For the CLI, the prompt returned after the first answer; the exit command itself has not been evidenced.

## Evidence inventory

The following link targets use the local `.png` filenames supplied in the final PowerShell listing. The chat uploads were WebP copies; confirm the on-disk PNG signatures rather than merely changing extensions.

| Evidence | Observation |
|---|---|
| [01_Python_Virtual_Environment](../screenshots/01_Python_Virtual_Environment.png) | Active Python 3.12.10 environment |
| [02_Dependency_Verification](../screenshots/02_Dependency_Verification.png) | Installed versions, pip check and imports |
| [03_Ollama_Model_and_Service_Verification](../screenshots/03_Ollama_Model_and_Service_Verification.png) | Ollama models and API available |
| [04_RAG_Integration_Verification](../screenshots/04_RAG_Integration_Verification.png) | Four PDF extraction, embedding and diagnostic retrieval/inference |
| [05_PDF_Ingestion_and_Indexing](../screenshots/05_PDF_Ingestion_and_Indexing.png) | Four PDF files, 91 chunks persisted |
| [06_Streamlit_Application](../screenshots/06_Streamlit_Application.png) | Interface launched |
| [07_English_RAG_Response](../screenshots/07_English_RAG_Response.png) | Meaningful RAG explanation citing Week 5 PDF page 7 |
| [08_Sinhala_RAG_Response](../screenshots/08_Sinhala_RAG_Response.png) | Incorrect repetitive Sinhala generation |
| [08a_Multilingual_Model_Performance_and_Language_Limitation](../screenshots/08a_Multilingual_Model_Performance_and_Language_Limitation.png) | Warm-model diagnostics and wrong-language translation |
| [09_Tamil_RAG_Response](../screenshots/09_Tamil_RAG_Response.png) | Incomplete Tamil response |
| [10_Translation_Assisted_Retrieval](../screenshots/10_Translation_Assisted_Retrieval.png) | Incorrect Sinhala answer in translated mode |
| [11_Unknown_Information_Handling](../screenshots/11_Unknown_Information_Handling.png) | English missing-information abstention |
| [12_Dynamic_PDF_Upload](../screenshots/12_Dynamic_PDF_Upload.png) | Week 1 PDF uploaded; NLP answer cites page 4 |
| [13_Comparative_Evaluation_Results](../screenshots/13_Comparative_Evaluation_Results.png) | 50 completed runs and automatic aggregates |
| [14_Final_Application_Verification](../screenshots/14_Final_Application_Verification.png) | Syntax and evidence inventory; human scoring then pending |
| [15_Standalone_RAG_CLI_Verification](../screenshots/15_Standalone_RAG_CLI_Verification.png) | CLI answers embedding-model question correctly |
| [16_Duplicate_Indexing_Verification](../screenshots/16_Duplicate_Indexing_Verification.png) | Two runs; 127 stored chunks each, with no count growth |

## Remaining targeted checks

- Repeat-ingestion count verification passed with the later five-PDF corpus. Retrieval equivalence after rebuilding, modified-file replacement and deletion have not been established. Preserve the original four-PDF experiment and result CSV files.
- Verify exit, blank input and an unavailable database for the CLI. Recompile final code after changes. Do not interpret syntax checks as full test coverage.
- The legacy `data/` directory was reported empty. Ensure private PDFs or credentials are not staged. Check evidence file signatures and final Git diff.
- Record the student-reviewed human assessment decisions, including ambiguous language and abstention/citation scoring.

**Student final verification:** The final technical verification confirmed that all five Python source files compiled successfully. The application demonstrated PDF ingestion, document retrieval, multilingual question processing, dynamic PDF uploads and standalone command-line execution.

A total of 30 evaluation questions were used across 50 experimental cases, with no recorded execution failures. Seventeen screenshots were collected to document the development, testing and experimental outcomes.

Repeated ingestion of the same five PDF documents produced an unchanged stored chunk count of 127, confirming duplicate-count prevention for the tested documents.

Although the application executed successfully, Sinhala and Tamil response quality remained limited. Document replacement, deletion and comprehensive automated unit testing have not been fully verified.
