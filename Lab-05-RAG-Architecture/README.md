# Lab 05 – RAG Architecture

## University Academic Knowledge Assistant

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Advanced topic:** Group 05 – Multilingual University RAG (allocation assumed from the previous group; confirm with lecturer).  
**Status:** Application demonstrated and comparative evaluation executed; final verification and academic review pending.

## Objective

The practical investigates how document retrieval can ground a local language model in university module material, and compares direct cross-lingual retrieval with retrieval using English-translated queries. The prototype covers PDF ingestion, persistent vector storage, a question-answering pipeline, a Streamlit interface and dynamic PDF uploads. It is not a university-wide information service.

## Documentation

- [Architecture](documentation/01_RAG_Architecture.md)
- [Implementation](documentation/02_Implementation.md)
- [Experimental results](documentation/03_Experimental_Results.md)
- [Testing and validation](documentation/04_Testing_and_Validation.md)
- [Challenges and learning outcomes](documentation/05_Challenges_and_Learning_Outcomes.md)

## Project layout

| File | Purpose |
|---|---|
| `ingest.py` | Extract PDF text, split and index chunks |
| `rag_pipeline.py` | Retrieve passages and generate grounded answers; standalone CLI |
| `multilingual_rag.py` | Direct and translated query retrieval, timing and sources |
| `app.py` | Streamlit chat interface and upload controls |
| `evaluate.py` | Batch comparison and CSV exports |
| `requirements.txt` | Recorded dependency versions |
| `results/` | Original dataset, raw outputs, aggregate and human review records |
| `screenshots/` | Actual setup and execution evidence |

Local PDFs, generated vector database, virtual environment and credentials are intentionally excluded from Git. Obtain the original documents through authorised university channels.

## Reproduction instructions

Use Windows PowerShell and Python 3.12.10. The existing environment used in the practical is `rag_env` under this laboratory directory; it was provisioned with dependencies for both remaining labs. The individual verification screenshots show checks of an existing installation, not a separate fresh install. A new user can recreate it with:

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

Install Ollama separately if needed, then obtain the specified models if absent:

```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
```

Place exactly the four original evaluation PDFs in `documents/` (see [implementation](documentation/02_Implementation.md)). Stop all processes using the database and start from a fresh `chroma_db` directory; preserve the old database outside the repository instead of deleting it. A later test of the corrected stable-ID implementation stored 127 chunks from five PDFs on both consecutive runs. This confirms no count growth for unchanged inputs in that test, not safe replacement or deletion of modified documents.

```powershell
python ingest.py
python rag_pipeline.py
# Enter a question; type exit to leave the CLI.
python -m streamlit run app.py --server.address 127.0.0.1
```

Open http://127.0.0.1:8501. Stop Streamlit before running the comparative evaluator. Back up the existing results before any re-execution because the evaluator writes the same output filenames.

```powershell
python -c "from evaluate import load_questions; load_questions()"
python evaluate.py
```

The recorded evaluation used four documents (64 PDF pages, 91 generated chunks), 30 questions and 50 runs. A fifth PDF was added only in the later upload demonstration. Do not include it when reproducing the original experiment.

## Results at a glance

All 50 runs returned responses without recorded execution errors. English baseline and Sinhala direct retrieval both achieved 87.5% page-level Recall@5; Sinhala translation-assisted recall was 37.5%. Tamil direct and translated recall were 75% and 87.5%, respectively. The supplied human-review scores indicate only 25% mean correctness overall (including unanswerable cases); meaningful Sinhala and Tamil generation remains unreliable. See the [results analysis](documentation/03_Experimental_Results.md) for denominators and limitations.

## Evidence and outstanding review

See [testing and validation](documentation/04_Testing_and_Validation.md) for the screenshot inventory. The standalone CLI and repeated-ingestion count checks have passed for the tested inputs. Confirm the final code version, screenshot formats, human scoring decisions and permission to share outputs. The student must complete individual observations and the required AI declaration; technical assistance, code-review suggestions and AI-assisted question preparation must be acknowledged accurately.
