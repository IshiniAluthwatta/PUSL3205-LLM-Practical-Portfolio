# Setup and configuration

## 1. Windows and Python

Use the existing working environment to avoid unnecessary reinstallations. In PowerShell, open the repository's `Lab-06-AI-Agents` folder, activate the existing `rag_env`, and run:

```powershell
python --version
ollama list
python -m pip check
Test-Path ..\Lab-05-RAG-Architecture\rag_pipeline.py
Test-Path ..\Lab-05-RAG-Architecture\chroma_db
```

Expected: Python 3.12 in the recorded environment, `llama3.2:3b` available, dependencies compatible and both Lab 05 paths True. The uploaded requirements.txt is a full environment snapshot, not a tested clean-install lockfile. It includes PyAutoGUI 0.9.54 and PyGetWindow 0.0.9; install them only if missing (`python -m pip install pyautogui pygetwindow`). For a fresh environment, use Python 3.12 and `python -m pip install -r requirements.txt`, then test imports and `pip check`; package availability and compatibility were not independently tested. Install/pull the exact embedding model used by the existing Lab 05 pipeline and run Lab 05 ingestion if its database is missing. Create `sandbox` locally; supply permitted PDF test documents, not confidential files.

```powershell
New-Item -ItemType Directory -Force sandbox | Out-Null
python -m pip show langchain-ollama pyautogui pygetwindow psutil google-api-python-client google-auth-oauthlib
python part_a_desktop_agent.py
# Type exit to leave each agent before running another.
python part_b_memory_agent.py
python part_c_rag_agent.py
python part_d_calendar_agent.py
```

## 2. Python Calendar OAuth

Enable Google Calendar API in the test Google Cloud project. Configure OAuth consent/audience, add your test account when required, create a Desktop OAuth client, and download its private configuration as `credentials.json` beside calendar_tools.py. The first Calendar request opens a browser to authorize the configured test account. `token.json` is generated locally. Never share these files. If previously exposed, revoke and rotate credentials, then reauthorize. Use the test calendar only. Default calendar ID is `primary`; optionally set `LAB06_CALENDAR_ID` locally.

## 3. n8n and RAG service

Check existing Docker container before starting a new one:

```powershell
docker ps -a --filter name=n8n
# If existing container is stopped:
docker start n8n
```

Only for a fresh installation, use the lab's original command:

```powershell
docker volume create n8n_data
docker run -d --name n8n --restart unless-stopped -p 5678:5678 -e GENERIC_TIMEZONE=Asia/Colombo -e TZ=Asia/Colombo -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

Open http://localhost:5678. In a separate PowerShell window in Lab 06 with the environment activated, run `python university_rag_api.py` and keep it open. The source binds to 127.0.0.1:8006; the original screenshot demonstrates access from Docker. Verify it on your setup rather than changing the bind address blindly. If Docker cannot reach it, troubleshoot Docker Desktop host networking/firewall locally; do not expose an unauthenticated RAG endpoint publicly.

```powershell
Invoke-RestMethod http://127.0.0.1:8006/health
 docker exec n8n node -e "fetch('http://host.docker.internal:8006/health').then(async r=>{if(!r.ok)throw new Error('HTTP '+r.status);console.log(await r.text())}).catch(e=>{console.error(e);process.exit(1)})"
```

Use the existing `Lab06 - Intelligent University Assistant` workflow, or import `n8n_workflows/Lab06_Intelligent_University_Assistant_Final.json` into a new private workflow. The six exports are retained; `01_simple_workflow.json` was renamed to remove the duplicate extension; its content is unchanged. The final export requires local credential remapping. The Chat Trigger uses response nodes. Set the Ollama credential to `http://host.docker.internal:11434`; both models use `llama3.2:3b`. Set workflow timezone to Asia/Colombo. Connect OAuth web credentials to Google Calendar, Sheets, Docs and Gmail with the callback shown by n8n (local deployment uses `http://localhost:5678/rest/oauth2-credential/callback`). Select your own test calendar and a test spreadsheet with a `Students` tab. Re-select spreadsheet and sheet in Read Student Records, Find Student Before Update, Update Student Record and Read Back Student Record. Reconnect each Google node to the corresponding account. Use a private test Gmail inbox. Never publish the chat publicly for this exercise.

## 4. Submission hygiene

The ZIP supplied for review contains actual local OAuth credentials/token, SQLite state and cache files. Do not upload it as-is. Revoke exposed authorization, rotate the client secret, and reauthorize locally. Review/redact account emails, client IDs, calendar IDs, document links and identifiers in screenshots and workflow exports before any public sharing. Keep private repository access restricted to the lecturer. Do not delete historical evidence or change working source solely to renumber screenshots. Remove sensitive tracked files from index and history if already committed; rotate credentials regardless. Check repository accessibility and every Markdown image link after merging the documentation.

```powershell
git status --short
git ls-files -- credentials.json token.json sandbox __pycache__
git check-ignore -v credentials.json token.json sandbox/agent_memory.sqlite3
```

If sensitive tracked files appear, stop before pushing. Review the whole repository for secret material and follow the repository's secure history-remediation process. The .gitignore alone cannot remove already tracked files. Do not include module handouts publicly unless permitted; keep permitted RAG documents locally.

The packaged copy excludes OAuth credentials, tokens, sandbox contents and Python caches. Source and six workflow exports remain unchanged. Screenshots and exports still contain account/resource identifiers; keep this copy private. Use the original local sandbox and Lab 05 dependencies to reproduce.
