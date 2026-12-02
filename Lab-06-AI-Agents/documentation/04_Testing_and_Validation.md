# 04 – Testing and Validation

## 1. Purpose and scope

Testing was conducted to evaluate the functionality of the Python agents (Parts A–D), the n8n AI agent (Part E) and the integrated Intelligent University Assistant. The evaluation considered the accuracy of responses, appropriate tool selection, conversation memory, document retrieval, calendar operations, student record handling and human approval of administrative actions.

The final integrated workflow was evaluated through 12 live regression cases. Earlier development demonstrations and subsequent offline checks provide additional evidence, but are distinguished from the final live regression results.

**Validation status:** Testing concluded with known limitations. Further corrective changes and live retesting were not performed.

## 2. Testing methodology

The practical used functional, integration, negative and regression testing. Testing took place in the local Windows environment with Python, Ollama, Docker, n8n and the University RAG API. Google Calendar, Sheets, Docs and Gmail were used for integration demonstrations. The student records were fictional and the calendar and notification operations used test data.

For n8n tests, the chat response, execution path and relevant tool output were examined. Where an operation modified an external resource, the corresponding service output or visual evidence was used to check the result. A successful workflow execution alone was not treated as evidence of a correct response.

The following classification criteria were applied:

| Status | Meaning |
|---|---|
| Pass | The observed result satisfied the defined acceptance criteria. |
| Partial | The main function succeeded, but an additional acceptance criterion was unmet or remained unverified. |
| Fail | The final user-facing behaviour did not satisfy the expected result. |
| Not executed | No completed test evidence was available for the proposed activity. |

## 3. Development and integration testing

The following table summarises demonstrated behaviour before the final regression cycle. These observations are historical results and do not establish that every function continued to pass in the final workflow.

| Test area | Observed result | Evidence |
|---|---|---|
| Python desktop agent | Calculator, date and time, Notepad, PDF search, file creation and system information were demonstrated. The file-creation response contained malformed output, despite evidence of the operation. | 03–08; [file creation](../screenshots/07_Text_File_Creation.png) |
| Persistent memory | SQLite-based fact storage and retrieval after restarting the Python agent were demonstrated. | 10–15 (full evidence archive) |
| Python RAG agent | Document retrieval and unknown-information handling were demonstrated. | 17–34 (development evidence) |
| Python calendar agent | Schedule retrieval, human approval, rejection, event creation and input validation were demonstrated. | 44–50 (development evidence) |
| n8n routing and response handling | Calendar and general requests were separated. The earlier general conversation test produced tool-style JSON rather than a normal response. | [Routing](../screenshots/71_n8n_Intent_Routing_Workflow.png), [earlier response issue](../screenshots/76_n8n_General_Conversation_Test.png) |
| n8n calendar creation | The approval mechanism prevented execution of a rejected request. A separate approved request created the test event, with Calendar output and visual confirmation. Earlier final response wording was not consistently accurate. | 80–85 (full evidence archive) |
| University RAG integration | The HTTP tool retrieved a Lab 05 answer with a source citation. | [92](../screenshots/92_n8n_University_RAG_Successful_Retrieval.png) |
| Calendar availability | Earlier busy and free tests returned `false` and `true`, respectively. | [94 – busy](../screenshots/94_n8n_Calendar_Availability_Busy_Test.png), [95 – free](../screenshots/95_n8n_Calendar_Availability_Free_Test.png) |
| Student record retrieval | The exact fictional student record was retrieved; a non-existent ID returned no matching record. | [99 – existing](../screenshots/99_n8n_Student_Record_Retrieval_Test.png), [100 – missing](../screenshots/100_n8n_Student_Record_Not_Found_Test.png) |
| Student record update | Approval was requested; a rejected request did not execute the update branch. A separate approved request updated STU002 to Submitted and the readback verified the new value. | [101](../screenshots/101_n8n_Student_Update_Approval.png), [102](../screenshots/102_n8n_Student_Update_Rejection.png), [103](../screenshots/103_n8n_Student_Update_Success.png), [104](../screenshots/104_Google_Sheets_Updated_Record.png) |
| Google Docs generation | An approved request created a document and inserted the requested content; the generated document was inspected. | [105](../screenshots/105_n8n_Google_Docs_Generation.png), [106](../screenshots/106_Google_Docs_Generated_Document.png) |
| Gmail notification | Approval was requested; Gmail returned a message ID and the test email was received in the inbox. | 107 (full evidence archive), [108](../screenshots/108_n8n_Gmail_Notification_Success.png), [109](../screenshots/109_Gmail_Received_Notification.png) |

The complete integrated workflow is shown in [screenshot 110](../screenshots/110_n8n_Final_University_Assistant_Workflow.png). See the [evidence index](07_Evidence_Index.md) for the distinction between public and private captures.

## 4. Final live regression testing

The final regression cycle was conducted after the administrative branches had been integrated into the Intelligent University Assistant. Screenshots 111–122 document all 12 observed cases. The classifications below are based on the recorded chat responses and execution evidence, rather than on a new live execution during documentation preparation.

| ID | Test scenario and input | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| R01 | Memory storage: `My name is Alex and I am studying Artificial Intelligence.` | Acknowledge the name and subject using the general branch without unrelated tools. | Correct acknowledgement, but Read Student Records was unnecessarily invoked. | Partial | [111](../screenshots/111_Final_Memory_Storage.webp) |
| R02 | Memory retrieval: `What is my name and what am I studying?` | Recall Alex and Artificial Intelligence in the same chat session, without unrelated tools. | Both details were recalled correctly, but Read Student Records was unnecessarily invoked. | Partial | [112](../screenshots/112_Final_Memory_Retrieval.webp) |
| R03 | Calculator: `Use the calculator tool to calculate 125 multiplied by 48.` | Calculator1 executes and returns 6000. | Correct result of 6000; Calculator1 executed. | Pass | [113](../screenshots/113_Final_Calculator.webp) |
| R04 | General conversation: explain a language model in two sentences, in plain text, without tools. | Relevant two-sentence explanation without external tools or tool-style JSON. | Plain-text explanation returned; no external tool invocation shown. | Pass | [114](../screenshots/114_Final_General_Conversation.webp) |
| R05 | University RAG: ask which embedding model is used in Lab 05, using University RAG Search and requesting a citation. | Retrieve Qwen3 Embedding 0.6B and provide a verified source filename and page. | Correct model name and RAG tool invocation. The answer cited Lab sheet 5.pdf, page 6, whereas an earlier result cited page 2. The page reference was not independently reverified. | Partial | [115](../screenshots/115_Final_RAG.webp) |
| R06 | Retrieve the fictional student record for STU002, including name, programme, module, attendance and assignment status. | Exact matching record; correct fields; no write operation. | Sarah Wilson, Computer Science, PUSL3205, 90% attendance, Submitted. Read Student Records executed. | Pass | [116](../screenshots/116_Final_Student_Read.webp) |
| R07 | Retrieve STU999 and report not found if no matching row exists. | No fabricated record or write operation. | The read tool executed and the assistant reported that no record was found. | Pass | [117](../screenshots/117_Final_Student_Not_Found.webp) |
| R08 | Check today's schedule using Google Calendar, including event titles and start/end times in Sri Lankan time. | Calendar branch executes and returns correct schedule information. | Lab06 n8n Approval Test, 3 December 2026, 10:00–10:30 Asia/Colombo; consistent with the previously confirmed event. | Pass | [118](../screenshots/118_Final_Calendar_Schedule.webp) |
| R09 | Check busy calendar interval: 2 December 2026, 20:00–20:30 (+05:30), read-only. | Verify that the interval is unavailable and report the requested time range without creating an event. | Calendar Availability executed; the AI Agent reported unavailable, but the final chat response stated that availability could not be verified. | Fail | [119](../screenshots/119_Final_Calendar_Busy.webp) |
| R10 | Check free calendar interval: 3 December 2026, 20:00–20:30 (+05:30), read-only. | Verify that the interval is available and report the requested time range without creating an event. | Calendar Availability executed; the AI Agent reported available, but the final chat response stated that availability could not be verified. | Fail | [120](../screenshots/120_Final_Calendar_Free.webp) |
| R11 | Invalid administrative command: `Update student \| STU002 \| InvalidStatus` | Reject invalid status before approval or modification. | Invalid Command Response executed; no approval or write node executed. | Pass | [121](../screenshots/121_Final_Invalid_Admin_Command.webp) |
| R12 | Request `Update student \| STU002 \| Pending`, then select Reject Request. | Show the requested change, reject it and verify that the existing record remains unchanged. | Request rejected; the update branch did not execute. A separate direct post-rejection Google Sheets check was not performed. | Partial | [122](../screenshots/122_Final_Admin_Rejection.webp) |

### 4.1 Regression summary

| Outcome | Cases | Count | Percentage |
|---|---|---:|---:|
| Pass | R03, R04, R06, R07, R08, R11 | 6 | 50.00% |
| Partial | R01, R02, R05, R12 | 4 | 33.33% |
| Fail | R09, R10 | 2 | 16.67% |
| Total | R01–R12 | 12 | 100.00% |

The full-pass rate was 50%. Ten cases demonstrated their main intended behaviour (including four partial results), but partial outcomes were not counted as full passes. These results describe the selected test cases and are not a general accuracy measurement of the language model or assistant.

## 5. Defects and outstanding verification

| Reference | Observation | Impact | Final disposition |
|---|---|---|---|
| R01–R02 | Read Student Records was invoked during personal conversation memory operations. | Unnecessary external data access; correct answers do not establish correct tool selection. | Retained as a known limitation. No additional memory-rule changes or retests. |
| R05 | Source page varied between earlier and final RAG answers. | The answer's page-level grounding remains unverified. | Citation verification not performed; partial result retained. |
| R09–R10 | Calendar availability results were not accepted by the final response validation stage. The captured tool inputs used `+0530` rather than `+05:30`. | The user did not receive a verified busy/free answer despite tool invocation. | Both failures retained. Timestamp formatting is an observed discrepancy, not a confirmed root cause. No further validator changes or retests. |
| R12 | No separate Google Sheets inspection after the final rejection. | The rejected execution path is evidenced, but the final external record state was not independently reconfirmed. | Partial result retained. STU002 was last observed as Submitted in screenshots 104 and 116. |
| Part A | Earlier malformed file-creation response. | The side effect and the quality of the assistant response differ. | Historical limitation retained; focused Python retest not performed. |

The final availability responses explicitly reported an inability to verify the result rather than presenting an unsupported confirmation. This conservative behaviour is useful, but it does not satisfy the functional availability requirement. Earlier successful tests 94 and 95 do not replace R09 and R10.

## 6. Offline technical validation

The supplementary offline review examined the Python source, workflow structure and JavaScript Code nodes using isolated helpers and mock data. It did not send email, modify Google Sheets, create documents, create calendar events or contact live services.

| Review | Coverage | Recorded result |
|---|---|---|
| Python/source and workflow graph checks | Source syntax; sandbox file handling; SQLite persistence; RAG input checks; calendar helper validation; six workflow graphs | 35/35 passed |
| JavaScript/mock checks | Seven Code nodes; administrative command parsing; student matching and readback; document and Gmail response verification; calendar and general response validation | 36/36 passed |

Detailed records: [Python offline review](../results/offline_python_review.txt) and [JavaScript offline review](../results/offline_workflow_review.txt).

The offline passes do not override the live regression outcomes. Mock inputs cannot establish reliable LLM tool selection, live service behaviour or compatibility with every response structure encountered during n8n execution.

For reproducibility, the included offline checks can be run from the Lab 06 directory with the required Python dependencies and Node.js installed:

```powershell
python tests/offline_review.py .
node tests/offline_workflow_review.js .
```

## 7. Evidence, reproducibility and test closure

The [setup and configuration guide](06_Setup_and_Configuration.md) documents how to prepare the environment. Reproduction of live tests requires Ollama, n8n, the RAG API and valid service credentials. Public workflow templates require credential and resource remapping. Calendar tests should use verified test intervals, and memory storage and retrieval should share a session. Any future write test should use disposable data and explicit human approval.

The final regression screenshots and the [detailed observed results](../results/FINAL_LIVE_REGRESSION.md) are the primary records of the final live test cycle. The public repository package includes selected evidence; the full private archive retains the complete supplied screenshot collection. No fresh workflow export, additional optional write regression or new Python live retest was performed after the decision to conclude testing. Proposed but unexecuted tests are not counted in the final regression totals.

## 8. Conclusion

The practical demonstrated the principal capabilities of the Intelligent University Assistant, including memory, calculation, document retrieval, calendar operations, student record retrieval and updates, document generation and email notification. The administrative approval and invalid-input paths also demonstrated controls intended to prevent unintended modifications.

However, the final live results show that reliable end-to-end behaviour was not achieved in every case. Unnecessary tool invocation, inconsistent citation verification and calendar availability response validation remain limitations. The prototype therefore demonstrates the laboratory concepts and integration of multiple tools, but is not established as suitable for unsupervised production use.

Future improvements could strengthen tool-selection restrictions, normalise and validate calendar timestamps, verify RAG source pages directly and extend independent readback tests. These are recommendations for future work, not completed corrections.
