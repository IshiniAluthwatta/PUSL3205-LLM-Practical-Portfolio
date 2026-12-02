# 01 – AI Agent Architecture

The final workflow uses an explicit command parser before intent-based AI routing. This avoids model-generated writes for three administrative actions. The diagrams below are derived from the final JSON, not a claim that all paths were tested live.

```mermaid
flowchart TD
    A[Chat Trigger] --> B[Parse Administrative Command]
    B --> C{Administrative command?}
    C -- No --> D{Calendar intent?}
    D -- Yes --> E[Calendar AI Agent]
    E --> F[Validate Calendar Response]
    F --> G[Calendar Chat Response]
    D -- No --> H[General AI Agent]
    H --> I[Normalize General Response]
    I --> J[General Chat Response]
    C -- Yes --> K{Valid request?}
    K -- No --> L[Invalid Command Response]
    K -- Yes --> M[Administrative Human Approval]
    M --> N{Approved?}
    N -- No --> O[Rejected Response]
    N -- Yes --> P{Student update?}
    P -- Yes --> Q[Find and verify unique student]
    Q --> R[Update and read back if unique]
    P -- No --> S{Document request?}
    S -- Yes --> T[Create document and insert content]
    S -- No --> U[Send Gmail notification]
    R --> V[Administrative Result]
    T --> V
    U --> V
```

Calendar agent: Ollama, Simple Memory, Calendar Get Many, Calendar Availability and a human-review tool wrapping Calendar Create. General agent: Ollama, Simple Memory1, Calculator1, University RAG Search and Read Student Records. Read operations do not require the administrative write approval. Final workflow: 40 nodes, 42 connections, seven JavaScript Code nodes; no disabled nodes or pinned data in the export.


See [implementation](02_Implementation.md) for component details and [testing](04_Testing_and_Validation.md) for observed outcomes.
