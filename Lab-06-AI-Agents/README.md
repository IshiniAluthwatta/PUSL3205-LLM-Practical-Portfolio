# Lab 06 — Building a Tool-Using AI Agent with Ollama

**Module:** PUSL3205 — Large Language Models and Generative AI  
**Assessment:** Individual practical portfolio  
**Status:** Documentation finalized; implementation retained with known regression limitations.

## Objective

Develop progressively from a desktop tool-using agent to a persistent-memory agent, a RAG agent, a calendar assistant and an integrated n8n university assistant. Demonstrate how local language models interact with tools and how external operations can be verified and controlled.

## Tasks, implementation, results and observations

### Part A — Calculator and desktop tools

Build a local tool-using agent with Llama 3.2 3B and LangChain. `part_a_desktop_agent.py` registers six tools defined in `desktop_tools.py`; `agent_core.py` binds the tools, invokes them and returns their outputs as tool messages. The loop is bounded to four model iterations. Calculator and Notepad use Windows GUI automation with target-window checks. File operations are restricted to the lab sandbox and existing files are not overwritten. Date/time and system information are read locally.

**Results:** Screenshot 03 shows 25 × 4 = 100 in Calculator. Screenshot 05 shows Notepad with text; screenshot 06 lists five PDFs; screenshot 07 shows a created test.txt but a malformed final tool-style reply. The uploaded sandbox test.txt contains Hello World. Screenshots 04 and 08 demonstrate date/time and system information.

**Observations:** GUI focus can fail on Windows; the code asks for manual focus and stops if the target loses focus. The Calculator tool computes an expected value separately and asks the user to verify the visible display; it does not read the GUI result. The file creation evidence establishes the side effect, not a clean final model reply.

Evidence: [03 — Calculator Agent](screenshots/03_Calculator_Agent.png) · [04 — Date and Time Tool](screenshots/04_Date_and_Time_Tool.png) · [05 — Notepad Agent](screenshots/05_Notepad_Agent.png) · [06 — PDF File Search](screenshots/06_PDF_File_Search.png) · [07 — Text File Creation](screenshots/07_Text_File_Creation.png) · [08 — System Information](screenshots/08_System_Information.png)

### Part B — Persistent SQLite memory

`part_b_memory_agent.py` detects explicitly supplied facts, stores them through `memory_tools.py`, and exposes Calculator and memory search. SQLite uses a unique memory key, parameterised SQL and an upsert; each subsequent lookup opens the database independently of conversation history.

**Results:** Screenshots 11, 13 and 15 show storage/recall, recall after restarting and database inspection. Screenshot 12 shows calculator execution; 14 shows unknown-memory handling.

**Observations:** The memory is local and unencrypted, shared by the single-user lab process. Explicit patterns do not parse arbitrary multi-fact sentences reliably. Use fictional facts and separate statements. This is different from n8n Simple Memory, which is session-based.

Evidence: [11 — Memory Storage and Recall](screenshots/11_Memory_Storage_and_Recall.png) · [12 — Memory Agent Calculator](screenshots/12_Memory_Agent_Calculator.png) · [13 — Persistent Memory After Restart](screenshots/13_Persistent_Memory_After_Restart.png) · [14 — Unknown Memory Handling](screenshots/14_Unknown_Memory_Handling.png) · [15 — SQLite Database Verification](screenshots/15_SQLite_Database_Verification.png)

### Part C — RAG-powered agent

`part_c_rag_agent.py` routes explicit arithmetic and personal-memory queries separately; document questions use `rag_tools.py` to import the existing Lab 05 `retrieve` and `format_docs` functions. It checks source/page metadata, retrieves up to five chunks and prompts the LLM to cite supporting evidence or abstain. The final citation-label check compares labels against retrieved context and retries once if necessary.

**Results:** Screenshots 17–34 record development and retests. Screenshot 30 specifically shows Qwen3 Embedding 0.6B with Lab sheet 5.pdf, page 2. Screenshot 32 records unknown-information handling; 33 and 34 preserve memory and calculator regression evidence.

**Observations:** Earlier routing and answer errors prompted stricter routing and citation validation. Matching a source label does not prove semantic support; the retrieved passage must be checked. The Lab 05 ChromaDB and pipeline are external dependencies, not contained in the Lab 06 ZIP.

Evidence: [17 — RAG Agent Memory Recall](screenshots/17_RAG_Agent_Memory_Recall.png) · [18 — RAG Agent Calculator](screenshots/18_RAG_Agent_Calculator.png) · [29 — Final RAG Definition](screenshots/29_Final_RAG_Definition.png) · [30 — Final Embedding Model](screenshots/30_Final_Embedding_Model.png) · [31 — Final Memory Database](screenshots/31_Final_Memory_Database.png) · [32 — Final Unknown Information](screenshots/32_Final_Unknown_Information.png) · [33 — Memory Regression Test](screenshots/33_Memory_Regression_Test.png) · [34 — Calculator Regression Test](screenshots/34_Calculator_Regression_Test.png)

### Part D — Google Calendar tools

`part_d_calendar_agent.py` extends the agent with schedule retrieval and confirmed event creation. `calendar_tools.py` uses Google Calendar OAuth, Asia/Colombo time, ISO 8601 validation and explicit approval. It checks title, time range and duration before an insert. The calendar ID defaults to primary.

**Results:** Screenshots 35–43 show setup; 44–50 demonstrate reading the daily schedule, approval/rejection, event creation and visual verification, plus invalid input. The demonstrated event on 2 December 2026 was 20:00–20:30 Sri Lankan time.

**Observations:** OAuth credentials and refresh tokens are private and should remain local. A successful insert must be verified using its returned ID and calendar view. An uncertain network outcome must not be retried blindly.

Evidence: [44 — Calendar Agent Schedule](screenshots/44_Calendar_Agent_Schedule.png) · [45 — Calendar Event Approval](screenshots/45_Calendar_Event_Approval.png) · [46 — Calendar Event Rejection](screenshots/46_Calendar_Event_Rejection.png) · [47 — Calendar Event Creation](screenshots/47_Calendar_Event_Creation.png) · [48 — Calendar Schedule Verification](screenshots/48_Calendar_Schedule_Verification.png) · [49 — Google Calendar Visual Verification](screenshots/49_Google_Calendar_Visual_Verification.png) · [50 — Calendar Input Validation](screenshots/50_Calendar_Input_Validation.png)

### Part E — n8n and local AI agents

Docker hosts n8n on localhost:5678; Ollama is accessed inside Docker at http://host.docker.internal:11434. Six workflow exports preserve development stages. The final chat trigger uses response nodes, two agent branches, separate memory components and tool integrations. `Validate Calendar Response` uses intermediate steps rather than accepting model-generated times.

**Results:** Screenshots 51–62 demonstrate setup, basic workflow, conversation, calculation and memory. Screenshots 65 and 66 expose a discrepancy (model 21:30 versus actual 20:30); 67–69 show deterministic correction and calculator regression. Screenshots 70–77 show routing and normalization development. Screenshots 80–83 show approval, rejection and actual event creation on 3 December 2026 from 10:00 to 10:30.

**Observations:** The small local model sometimes emits textual tool proposals or invokes Calculator unnecessarily (72–73, 76–77). The normalizer handles standalone JSON, not every mixed prose/JSON response. Earlier 84–85 are not reliable proof of final user-facing rejection wording. Final regression evidence shows remaining limitations; no further fixes or retests were performed.

Evidence: [54 — n8n Simple Workflow](screenshots/54_n8n_Simple_Workflow.png) · [60 — n8n AI Agent Calculator](screenshots/60_n8n_AI_Agent_Calculator.png) · [62 — n8n AI Agent Memory Retrieval](screenshots/62_n8n_AI_Agent_Memory_Retrieval.png) · [65 — n8n Calendar Retrieval Result](screenshots/65_n8n_Calendar_Retrieval_Result.png) · [66 — n8n Calendar Tool Output](screenshots/66_n8n_Calendar_Tool_Output.png) · [68 — n8n Calendar Corrected Result](screenshots/68_n8n_Calendar_Corrected_Result.png) · [74 — n8n Calculator Routing Test](screenshots/74_n8n_Calculator_Routing_Test.png) · [76 — n8n General Conversation Test](screenshots/76_n8n_General_Conversation_Test.png) · [80 — n8n Calendar Approval Request](screenshots/80_n8n_Calendar_Approval_Request.png) · [81 — n8n Calendar Event Rejection](screenshots/81_n8n_Calendar_Event_Rejection.png) · [82 — n8n Calendar Event Creation](screenshots/82_n8n_Calendar_Event_Creation.png) · [83 — n8n Calendar Event Visual Verification](screenshots/83_n8n_Calendar_Event_Visual_Verification.png)

### Final exercise — Intelligent University Assistant

The final workflow first parses explicit administrative commands; valid write requests pass a human approval node before any action. Other messages go through the calendar/general intent router. The calendar branch lists today’s events, checks availability and gates event creation via human review. The general branch exposes Calculator, session memory, University RAG Search and read-only student lookup. The administrative branch checks unique student ID, updates assignment status and reads it back, creates a Google Doc and inserts content, or sends a Gmail notification.

**Results:** RAG API health/connectivity and a grounded answer appear in 87–92. Busy/free availability results appear in 94–95. Student STU002 (Sarah Wilson, Computer Science, PUSL3205, 90%) was read with Pending status (99), then updated to Submitted (103–104); missing STU999 returns no row (100). Screenshots 101–102 record approval and rejection. Screenshots 105–106 show document creation and actual content; 107–109 show Gmail approval, send acceptance and receipt. Screenshot 110 shows the integrated workflow.

**Observations:** Structured write commands bypass unpredictable LLM tool selection. Student records are fictional. Approval is not authentication; the workflow has no production access-control or audit assurance. Calendar list is today-only; availability parameters are model-generated and should be checked against the requested interval. Google Docs creation can partially succeed; Gmail ID indicates acceptance, not delivery; inbox evidence demonstrates receipt in the test account. The final integrated workflow has not yet been rerun end-to-end in this review.

Evidence: [89 — University RAG API Grounded Answer](screenshots/89_University_RAG_API_Grounded_Answer.png) · [92 — n8n University RAG Successful Retrieval](screenshots/92_n8n_University_RAG_Successful_Retrieval.png) · [94 — n8n Calendar Availability Busy Test](screenshots/94_n8n_Calendar_Availability_Busy_Test.png) · [95 — n8n Calendar Availability Free Test](screenshots/95_n8n_Calendar_Availability_Free_Test.png) · [99 — n8n Student Record Retrieval Test](screenshots/99_n8n_Student_Record_Retrieval_Test.png) · [100 — n8n Student Record Not Found Test](screenshots/100_n8n_Student_Record_Not_Found_Test.png) · [101 — n8n Student Update Approval](screenshots/101_n8n_Student_Update_Approval.png) · [102 — n8n Student Update Rejection](screenshots/102_n8n_Student_Update_Rejection.png) · [103 — n8n Student Update Success](screenshots/103_n8n_Student_Update_Success.png) · [104 — Google Sheets Updated Record](screenshots/104_Google_Sheets_Updated_Record.png) · [105 — n8n Google Docs Generation](screenshots/105_n8n_Google_Docs_Generation.png) · [106 — Google Docs Generated Document](screenshots/106_Google_Docs_Generated_Document.png) · [107 — n8n Gmail Approval](screenshots/107_n8n_Gmail_Approval.png) · [108 — n8n Gmail Notification Success](screenshots/108_n8n_Gmail_Notification_Success.png) · [109 — Gmail Received Notification](screenshots/109_Gmail_Received_Notification.png) · [110 — n8n Final University Assistant Workflow](screenshots/110_n8n_Final_University_Assistant_Workflow.png)

## Learning outcomes

- Distinguish model-generated text from actual tool execution, and use bounded tool loops and explicit routing.
- Persist and query structured facts with SQLite, while distinguishing session memory from persistent storage.
- Integrate an existing document-retrieval pipeline and check source labels; abstain when information is insufficient.
- Configure OAuth and use ISO 8601 timestamps and human approval for actions with external side effects.
- Build deterministic n8n administrative workflows, validate inputs, verify outputs and use evidence from independent systems.

## Run and reproduce

See [setup and configuration](documentation/06_Setup_and_Configuration.md) and [final regression testing](documentation/04_Testing_and_Validation.md). The original source code and six n8n exports remain unchanged. Python 3.12 was used in the recorded environment; the full requirements snapshot is included. Windows is required for actual Calculator and Notepad tests. Lab 05 must exist as a sibling folder with its working ChromaDB. Never commit OAuth tokens, credentials or the local SQLite database.

## Supporting documentation

- [AI agent architecture](documentation/01_AI_Agent_Architecture.md)
- [Experimental results](documentation/03_Experimental_Results.md)
- [Setup and configuration](documentation/06_Setup_and_Configuration.md)

- [Implementation and architecture](documentation/02_Implementation.md)
- [Screenshot index and evidence assessment](documentation/07_Evidence_Index.md)
- [Regression test guide](documentation/04_Testing_and_Validation.md)
- [Lab-specific reflection](documentation/05_Challenges_and_Learning_Outcomes.md)
- [Offline Python review](results/offline_python_review.txt) and [offline JavaScript review](results/offline_workflow_review.txt)
- [Final supporting report](documentation/Lab06_Final_Report.docx)

## Validation scope

35/35 offline Python/source and graph checks, and 36/36 offline JavaScript/mock checks passed in the review environment. These are supplemental checks, not live Windows, Ollama, ChromaDB, n8n or Google API execution. Final live regression evidence (111–122) is recorded: 6 passed, 4 partially passed, 2 failed (12 observed cases). Screenshots 09 and 16 are not in the archive; numbering gaps alone do not establish missing lab tasks.

## Final regression closure

6 passed, 4 partially passed, 2 failed (12 observed cases). See [final result log](results/FINAL_LIVE_REGRESSION.md). No further calendar validator changes, R09/R10 retests, memory prompt changes or retests, independent RAG citation verification, post-rejection Sheet verification, or fresh workflow export were performed. Earlier successful availability tests (94–95) are historical demonstrations, not final regression passes. The exact cause of the final availability validation failures was not independently established. STU002 was last shown as Submitted in 104 and 116; no later direct sheet check is claimed. The existing final JSON matches the supplied standalone final JSON byte-for-byte; it was not re-exported after regression.

## References and acknowledgement

- PUSL3205, *Lab sheet 6.pdf*, pp. 1–11 (module-provided laboratory instructions).
- PUSL3205, *Lab sheet 5.pdf*, p. 2 (model and RAG stack).
- PUSL3205, *Enhanced Assessment Brief 26–27*, Practical Assignment Brief and Deliverables and Submissions (module-provided assessment brief).
- Existing Lab 05 implementation: `../Lab-05-RAG-Architecture/rag_pipeline.py`.

