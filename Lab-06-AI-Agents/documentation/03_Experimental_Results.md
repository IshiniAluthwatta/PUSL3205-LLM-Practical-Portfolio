# 03 – Experimental Results

The documented runs are functional demonstrations rather than a controlled performance benchmark. Earlier successful runs must not replace later failures in final regression reporting.

| Activity | Observed outcome | Qualification |
|---|---|---|
| Python desktop tools | Calculator 25 × 4 = 100; Notepad and file operations demonstrated | File creation reply malformed; GUI verification manual |
| SQLite memory | Facts recalled after process restart | Single-user local database |
| Python RAG | Embedding question answered with Lab sheet 5.pdf, page 2 | Citation labels alone do not verify semantic support |
| Calendar | 2 Dec event 20:00–20:30; approved n8n event 3 Dec 10:00–10:30 | Earlier incorrect model end time; tool data authoritative |
| n8n RAG | Qwen3 Embedding 0.6B returned | Later page 6 citation not independently checked |
| Availability | Earlier busy and free checks returned false and true | Final two chat validation tests failed |
| Student records | STU002 read and approved update to Submitted; STU999 not found | Last recorded status Submitted; later direct check waived |
| Document | Document created and content inserted | Visual verification captured |
| Gmail | API returned message ID; inbox receipt captured | Demonstrates test delivery only |

Offline review recorded 35/35 Python/source/graph checks and 36/36 JavaScript/mock checks. These are not live service tests. Final regression: **6 pass, 4 partial, 2 fail** (12 cases; 50% full pass). No new live execution was performed for this package.

See [final regression record](../results/FINAL_LIVE_REGRESSION.md), [offline Python review](../results/offline_python_review.txt), [offline workflow review](../results/offline_workflow_review.txt) and [evidence index](07_Evidence_Index.md).
