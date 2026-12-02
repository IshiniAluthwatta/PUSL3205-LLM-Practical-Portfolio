# Implementation and architecture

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

## Python and workflow components

| File | Responsibility |
|---|---|
| `agent_core.py` | Bounded tool loop, tool-call IDs, duplicate-call protection |
| `desktop_tools.py` | Calculator, Notepad, date/time, file search/create, system information |
| `memory_tools.py` | SQLite schema, save/upsert and search |
| `rag_tools.py` | Import and validate Lab 05 retrieval and source metadata |
| `calendar_tools.py` | OAuth, schedule retrieval, event validation/creation |
| `part_a_desktop_agent.py` | Desktop agent and local ChatOllama initialization |
| `part_b_memory_agent.py` | Explicit fact storage and persistent retrieval |
| `part_c_rag_agent.py` | Intent routing, grounded answer and citation checks |
| `part_d_calendar_agent.py` | Calendar routing and interactive approval |
| `university_rag_api.py` | Local HTTP health and RAG endpoints |

## Part A — Calculator and desktop tools

Build a local tool-using agent with Llama 3.2 3B and LangChain. `part_a_desktop_agent.py` registers six tools defined in `desktop_tools.py`; `agent_core.py` binds the tools, invokes them and returns their outputs as tool messages. The loop is bounded to four model iterations. Calculator and Notepad use Windows GUI automation with target-window checks. File operations are restricted to the lab sandbox and existing files are not overwritten. Date/time and system information are read locally.

**Evidence:** Screenshot 03 shows 25 × 4 = 100 in Calculator. Screenshot 05 shows Notepad with text; screenshot 06 lists five PDFs; screenshot 07 shows a created test.txt but a malformed final tool-style reply. The uploaded sandbox test.txt contains Hello World. Screenshots 04 and 08 demonstrate date/time and system information.

**Limitations:** GUI focus can fail on Windows; the code asks for manual focus and stops if the target loses focus. The Calculator tool computes an expected value separately and asks the user to verify the visible display; it does not read the GUI result. The file creation evidence establishes the side effect, not a clean final model reply.

## Part B — Persistent SQLite memory

`part_b_memory_agent.py` detects explicitly supplied facts, stores them through `memory_tools.py`, and exposes Calculator and memory search. SQLite uses a unique memory key, parameterised SQL and an upsert; each subsequent lookup opens the database independently of conversation history.

**Evidence:** Screenshots 11, 13 and 15 show storage/recall, recall after restarting and database inspection. Screenshot 12 shows calculator execution; 14 shows unknown-memory handling.

**Limitations:** The memory is local and unencrypted, shared by the single-user lab process. Explicit patterns do not parse arbitrary multi-fact sentences reliably. Use fictional facts and separate statements. This is different from n8n Simple Memory, which is session-based.

## Part C — RAG-powered agent

`part_c_rag_agent.py` routes explicit arithmetic and personal-memory queries separately; document questions use `rag_tools.py` to import the existing Lab 05 `retrieve` and `format_docs` functions. It checks source/page metadata, retrieves up to five chunks and prompts the LLM to cite supporting evidence or abstain. The final citation-label check compares labels against retrieved context and retries once if necessary.

**Evidence:** Screenshots 17–34 record development and retests. Screenshot 30 specifically shows Qwen3 Embedding 0.6B with Lab sheet 5.pdf, page 2. Screenshot 32 records unknown-information handling; 33 and 34 preserve memory and calculator regression evidence.

**Limitations:** Earlier routing and answer errors prompted stricter routing and citation validation. Matching a source label does not prove semantic support; the retrieved passage must be checked. The Lab 05 ChromaDB and pipeline are external dependencies, not contained in the Lab 06 ZIP.

## Part D — Google Calendar tools

`part_d_calendar_agent.py` extends the agent with schedule retrieval and confirmed event creation. `calendar_tools.py` uses Google Calendar OAuth, Asia/Colombo time, ISO 8601 validation and explicit approval. It checks title, time range and duration before an insert. The calendar ID defaults to primary.

**Evidence:** Screenshots 35–43 show setup; 44–50 demonstrate reading the daily schedule, approval/rejection, event creation and visual verification, plus invalid input. The demonstrated event on 2 December 2026 was 20:00–20:30 Sri Lankan time.

**Limitations:** OAuth credentials and refresh tokens are private and should remain local. A successful insert must be verified using its returned ID and calendar view. An uncertain network outcome must not be retried blindly.

## Part E — n8n and local AI agents

Docker hosts n8n on localhost:5678; Ollama is accessed inside Docker at http://host.docker.internal:11434. Six workflow exports preserve development stages. The final chat trigger uses response nodes, two agent branches, separate memory components and tool integrations. `Validate Calendar Response` uses intermediate steps rather than accepting model-generated times.

**Evidence:** Screenshots 51–62 demonstrate setup, basic workflow, conversation, calculation and memory. Screenshots 65 and 66 expose a discrepancy (model 21:30 versus actual 20:30); 67–69 show deterministic correction and calculator regression. Screenshots 70–77 show routing and normalization development. Screenshots 80–83 show approval, rejection and actual event creation on 3 December 2026 from 10:00 to 10:30.

**Limitations:** The small local model sometimes emits textual tool proposals or invokes Calculator unnecessarily (72–73, 76–77). The normalizer handles standalone JSON, not every mixed prose/JSON response. Earlier 84–85 are not reliable proof of final user-facing rejection wording. Final regression evidence shows remaining limitations; no further fixes or retests were performed.

## Final exercise — Intelligent University Assistant

The final workflow first parses explicit administrative commands; valid write requests pass a human approval node before any action. Other messages go through the calendar/general intent router. The calendar branch lists today’s events, checks availability and gates event creation via human review. The general branch exposes Calculator, session memory, University RAG Search and read-only student lookup. The administrative branch checks unique student ID, updates assignment status and reads it back, creates a Google Doc and inserts content, or sends a Gmail notification.

**Evidence:** RAG API health/connectivity and a grounded answer appear in 87–92. Busy/free availability results appear in 94–95. Student STU002 (Sarah Wilson, Computer Science, PUSL3205, 90%) was read with Pending status (99), then updated to Submitted (103–104); missing STU999 returns no row (100). Screenshots 101–102 record approval and rejection. Screenshots 105–106 show document creation and actual content; 107–109 show Gmail approval, send acceptance and receipt. Screenshot 110 shows the integrated workflow.

**Limitations:** Structured write commands bypass unpredictable LLM tool selection. Student records are fictional. Approval is not authentication; the workflow has no production access-control or audit assurance. Calendar list is today-only; availability parameters are model-generated and should be checked against the requested interval. Google Docs creation can partially succeed; Gmail ID indicates acceptance, not delivery; inbox evidence demonstrates receipt in the test account. The final integrated workflow has not yet been rerun end-to-end in this review.

## Administrative commands

- `Update student | STU002 | Submitted` — only Pending/Submitted supported; exact unique ID required.
- `Create document | Title | Document content` — create then insert content and check returned document ID/replies.
- `Send email | your email address | Subject | Message` — basic email syntax validation and returned message ID.

Use exactly one pipe delimiter between fields; the parser splits on every pipe. These operations are limited to approved test records/accounts. Invalid recognised commands are rejected; arbitrary text is routed to agents. There is no claim of production authorization, concurrency control or full natural-language administrative parsing.

## Final regression closure

6 passed, 4 partially passed, 2 failed (12 observed cases). No further calendar validator changes, R09/R10 retests, memory prompt changes or retests, independent RAG citation verification, post-rejection Sheet verification, or fresh workflow export were performed. Earlier successful availability tests (94–95) are historical demonstrations, not final regression passes. The exact cause of the final availability validation failures was not independently established. STU002 was last shown as Submitted in 104 and 116; no later direct sheet check is claimed. The existing final JSON matches the supplied standalone final JSON byte-for-byte; it was not re-exported after regression. See [results](../results/FINAL_LIVE_REGRESSION.md).
