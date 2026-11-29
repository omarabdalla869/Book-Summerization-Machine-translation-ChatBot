# Document Research Assistant

A Python prototype for uploading PDFs, producing English or Arabic summaries, translating material, and asking questions about uploaded documents. FastAPI handles the API and Streamlit provides the interface.

```mermaid
flowchart LR
  UI[Streamlit interface] --> API[FastAPI routes]
  API --> PDF[PDF extraction]
  PDF --> S[Summarization and translation]
  PDF --> V[Embedding and ChromaDB indexing]
  V --> A[Document question answering]
```

| Path | Purpose |
| --- | --- |
| [`backend/`](backend/) | API, authentication routes, document services, and indexing |
| [`frontend/app.py`](frontend/app.py) | Streamlit pages and API client |
| [`requirements.txt`](requirements.txt) | Python dependencies |
| [Screenshots](screenshots/) | Existing UI captures |

From the repository root in a virtual environment:

```bash
python -m pip install -r requirements.txt
python -m uvicorn --app-dir backend main:app --reload
```

In a second terminal with the same environment:

```bash
python -m streamlit run frontend/app.py
```

Review provider configuration before using model-backed features. Keep credentials in local environment settings. Use sample PDFs for evaluation and expect model downloads or provider-dependent behavior for some paths.

**Status:** Research prototype. Startup commands follow the repository layout and were not executed for this documentation update.
