# Copilot / AI agent instructions — Support Ticket Project

Summary
- This repo is a small prototype monorepo with three top-level folders: `backend/`, `frontend/`, and `models/`.
- A working prototype appears in the notebook `Untitled-1.ipynb` which contains a FastAPI app and a Streamlit UI used during development.

Big picture
- Backend: a FastAPI app exposes a single endpoint `POST /predict` that accepts JSON `{ "text": "..." }` and returns `{ "priority": <label>, "confidence": <float> }`.
- Models: serialized artifacts are stored as joblib pickles under `models/` (seen as `models/model.pkl` and `models/vectorizer.pkl` in the code). The backend loads them at startup with `joblib.load`.
- Frontend: a lightweight Streamlit prototype posts to the API using `requests.post("http://localhost:8000/predict", json={"text": text})`.

Data flow / integration points
- Frontend -> Backend: POST /predict JSON body: `{ "text": string }`.
- Backend processing: text is vectorized via the stored `vectorizer`, predicted via classifier (`predict` and `predict_proba`), and the API returns label + confidence (rounded to 2 decimals).
- Model artifacts are external binary files (joblib). Agents should not attempt to regenerate these unless instructed; treat them as externally-produced inputs.

Key, discoverable files to inspect
- Prototype notebook (UI + API): [Untitled-1.ipynb](Untitled-1.ipynb#L1-L200)
- Models directory (pickles expected): `models/`

Dependencies & runtime notes
- Code references these Python packages: `fastapi`, `pydantic`, `uvicorn`, `streamlit`, `requests`, `joblib`, `nltk`, and `scikit-learn`.
- The prototype calls `nltk.download('stopwords')` at runtime; ensure NLTK data is available in the environment before running the service.
- The code relies on classifier objects exposing `predict` and `predict_proba` (i.e., a scikit-learn-style classifier).

Quick dev/run examples (what worked for the prototype)
- Activate the repository venv (PowerShell):
  - `& C:\support_ticket_project\venv\Scripts\Activate.ps1`
- Start API (assumes you have an importable `backend.app:app`):
  - `uvicorn backend.app:app --reload --port 8000`
  - If you are extracting the notebook prototype into a script, ensure the FastAPI `app` variable is at module top-level so `uvicorn` can import it.
- Call the API (curl):
  - `curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"text":"my issue description"}'`
- Run the Streamlit prototype (after extracting to a .py file in `frontend/`):
  - `streamlit run frontend/app.py`

Project-specific conventions and patterns
- Model artifact locations are relative to the backend: code expects `../models/model.pkl` and `../models/vectorizer.pkl` when run from a `backend/` module — preserve those relative paths when adding code or tests.
- Lightweight prototype lives in a Jupyter notebook combining backend and frontend; prefer splitting into `backend/` and `frontend/` modules for production code, but treat the notebook as the canonical reference for behavior.
- The API returns simple JSON with `priority` and `confidence` keys; keep that contract stable when modifying code or adding endpoints.

What an AI agent should do first
- Inspect `Untitled-1.ipynb` to learn the exact preprocessing and API contract.
- Verify presence of `models/model.pkl` and `models/vectorizer.pkl` before running or emulating inference.
- Ensure the virtual environment has NLTK data (stopwords) available.

Limitations / things not present
- There are no automated tests, CI config, or an existing `requirements.txt` in the repository to infer exact versions — request guidance if versions are needed.

If anything here is outdated or you want me to expand an area (detailed run scripts, requirements file, or split notebook into backend/frontend modules), tell me which part to prioritize.
