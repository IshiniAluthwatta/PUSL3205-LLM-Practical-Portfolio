# 02 – Implementation

## Verified development environment

| Component | Observed version/configuration |
|---|---|
| Python | 3.12.10, Windows virtual environment `rag_env` |
| Ollama | 0.40.18 |
| Llama | `llama3.2:3b`, model ID `a80c4f17acd5` |
| Embedding | `qwen3-embedding:0.6b`, model ID `ac6da0dfba84`; 1,024 dimensions observed |
| LangChain / community | 1.5.2 / 0.4.2 |
| LangChain Ollama / Chroma | 1.2.0 / 1.2.0 |
| LangChain text splitters | 1.2.0 |
| ChromaDB | 1.5.9 |
| Streamlit | 1.67.0 |
| PyMuPDF | 2.2 |
| Sentence Transformers | 6.3.0 installed; not a separate evaluated embedder |

The integration smoke test extracted text from 64 pages, retrieved the correct sentence from a two-sentence temporary collection and obtained READY from the LLM. It verified infrastructure rather than university answer quality.

## Original experimental knowledge base

| Source PDF (exact filename) | Pages | Extracted characters in diagnostic |
|---|---:|---:|
| `Lab sheet 5.pdf` | 6 | 4,458 |
| `Lab sheet 6.pdf` | 12 | 4,791 |
| `PUSL3205 Enchanced Assessment Brief 26-27 (2).pdf` | 15 | 29,253 |
| `Week 5.pdf` | 31 | 11,675 |
| Total | 64 | 50,177 |

`Week 1.pdf` was added after the comparative experiment. Its upload demonstration must not be confused with the original corpus. Page numbers in citations refer to one-based PDF pages, not necessarily the printed slide/page labels.

## Module responsibilities

- `ingest.py`: paths anchored to the file location; PDF extraction using PyMuPDFLoader; recursive splitting with size 1,000 and overlap 200; empty-text filtering; persistent ChromaDB storage. Original run produced 91 chunks. The later correction uses SHA-256 IDs derived from source filename, page, chunk position and text. Two consecutive ingestion runs over the same five PDFs each generated and stored 127 chunks. This is a post-experiment check; replacement and deletion of modified sources remain unverified.
- `rag_pipeline.py`: `get_vectorstore`, `retrieve`, `format_docs`, `answer_from_context`; top-k = 5; source/page labels passed into the prompt. The new CLI was demonstrated successfully, but final source was not supplied for inspection.
- `multilingual_rag.py`: validates language and mode; direct query or LLM English translation; retrieves evidence and generates in the original question language. Measures retrieval-stage, generation-stage and total time. Retrieval-stage timing includes translation when applicable.
- `app.py`: language/mode controls, session display of messages, multi-file upload, PDF filename/signature checks, skips existing filenames, indexing and expandable evidence. Available source PDFs are a file listing, not a verified database inventory. Signature checking is not comprehensive file validation.
- `evaluate.py`: validates CSV fields and executes one English condition and two conditions per non-English language. Persists raw outputs and automatic metrics. Human scoring is a separate review operation.

## Model configuration during evaluation

| Parameter | Answer generation | Query translation |
|---|---:|---:|
| Model | llama3.2:3b | llama3.2:3b |
| Temperature | 0.0 | 0.0 |
| Context capacity | 4,096 | 4,096 |
| Maximum output tokens | 128 | 64 |
| Keep alive | 15m | 15m |
| HTTP timeout | 120 s | 120 s |

These are the settings reported after the latency troubleshooting. The timeout is an HTTP-client inactivity setting, not a guaranteed end-to-end deadline. The output cap can truncate responses. The generation prompt requests answers from context, abstention for missing information, and preservation of codes and source references. Prompt instructions are not guarantees of factuality.

## Data integrity and repository hygiene

Keep the four original evaluation CSV inputs/outputs and the separately reviewed metrics unchanged when testing later fixes. Do not commit `rag_env/`, `chroma_db/`, caches, tokens, credentials or unauthorised PDFs. The legacy `data/` directory was reported empty; exclude obsolete or private files from staging. The environment was reused between labs and verified individually; record this accurately. Repeated ingestion of unchanged inputs passed the count check. Existing-file replacement and deletion require distinct tests.

**Student implementation review:** The final application includes PDF ingestion, persistent vector storage, document retrieval, multilingual question answering, a Streamlit interface and comparative evaluation.

One issue identified during development was the possibility of duplicate document chunks being inserted during repeated ingestion. Deterministic SHA-256 chunk identifiers were introduced to address this issue. Two consecutive ingestion executions using five PDF documents produced and stored 127 chunks each, confirming that the stored chunk count did not increase.

The standalone command-line interface was also verified by asking a question about the embedding model specified for Lab 05. The application correctly identified Qwen3 Embedding 0.6B and provided the relevant source reference.
