# 01 – RAG Architecture

## Requirements and scope

Lab sheet 5, PDF pages 1–4, specifies Python, LangChain, ChromaDB, Ollama, a standalone RAG pipeline, a small chat interface and user-uploadable PDFs. Pages 5–6 describe the advanced group activity: an enhanced application, architecture diagram, source/setup instructions, evaluation data, comparative results, technical discussion and demonstration. Group 05 evaluates English, Sinhala and Tamil questions against university documents. The group allocation should be confirmed.

## Offline ingestion

```mermaid
flowchart TD
    A[University PDF files] --> B[PyMuPDFLoader: extract text and page metadata]
    B --> C[Recursive text splitting]
    C --> D[Qwen3 Embedding 0.6B]
    D --> E[Persistent ChromaDB index]
```

The reviewed implementation splits text into chunks with a maximum configured size of 1,000 characters and 200-character overlap, discards empty chunks and associates source filenames with page metadata. The observed initial ingestion produced 91 chunks from four PDFs. Chunk counts are not page counts.

## Online question answering and comparison

```mermaid
flowchart TD
    Q[Question and selected language] --> M{Retrieval mode}
    M -->|Direct| D[Original question]
    M -->|Translated| T[Translate question into English using Llama 3.2]
    D --> E[Qwen3 query embedding]
    T --> E
    E --> R[Retrieve top 5 ChromaDB chunks]
    V[Persistent ChromaDB] --> R
    R --> C[Format passages with source and page labels]
    Q --> P[Original question and requested answer language]
    C --> G[Llama 3.2 3B answer generation]
    P --> G
    G --> U[Answer, retrieval details and timings]
```

English direct retrieval is the baseline reference condition, not a separate retrieval algorithm. Sinhala and Tamil each use direct and translation-assisted conditions. All five conditions share the same embedding model, source collection, splitting settings, top-k and answer generator. The translated mode changes the query sent to retrieval but generation uses the original question and requested language.

The interface stores chat messages for display. The reviewed code does not pass prior conversation turns into each generation request, so this is not evidence of persistent conversational memory. Lab 06 can reuse the retrieval functionality separately.

## Design review prompts

- Explain why the same index and retrieval count are necessary for comparing the two modes.
- Explain the difference between page-level evidence retrieval and factual answer correctness.
- Discuss why an English translation error can propagate into retrieval, then generation.
- Confirm whether a separate embedding model comparison is required by the lecturer: the recorded experiment compares query strategies using one multilingual embedding model, not multiple embedding models.

**Student design rationale:** The architecture uses a local language model combined with a persistent vector database to retrieve information from university documents. Qwen3 Embedding 0.6B supports multilingual retrieval, while Llama 3.2 3B generates answers using the retrieved context.

Maintaining the same document collection, embedding model and retrieval count across the experimental conditions allows a more consistent comparison between direct and translation-assisted retrieval. However, the experimental results demonstrate that accurate document retrieval does not necessarily guarantee accurate multilingual answer generation.

The architecture also supports dynamic PDF ingestion, allowing the knowledge base to be extended without retraining the language model.
