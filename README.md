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

## Setup

From the repository root, in a virtual environment:

```bash
python -m pip install -r requirements.txt
```

### Configuration

| Setting | Required | Purpose |
| --- | --- | --- |
| `COHERE_API_KEY` | Yes | Summaries, translation, and question answering call Cohere. Put it in an untracked `.env` file or your environment. |
| `UPLOAD_DIR` | No | Where the interface saves uploads. Defaults to `uploads/` at the repository root. |
| `AMIRI_FONT_PATH` | No | Location of the Arabic PDF font. Defaults to `fonts/Amiri-Regular.ttf`. |

**Arabic PDF font:** the font is not included. Download `Amiri-Regular.ttf` from the [Amiri project](https://github.com/aliftype/amiri) (SIL Open Font License) and place it in `fonts/`. Without it the API still starts and returns Arabic translations, but the Arabic PDF is not created.

## Run

Start the API from inside `backend/`, because it uses paths relative to that folder:

```bash
cd backend
python -m uvicorn main:app --reload
```

In a second terminal, from the repository root:

```bash
python -m streamlit run frontend/app.py
```

The first API start downloads the embedding and FLAN-T5 models from Hugging Face. The interface and the API must run on the same machine, because the interface sends the API a local file path.

## Known limitations

- Dependency versions are not pinned, and newer LangChain releases moved some modules this code imports.
- Guest upload reads a login field that is not set for guests.
- The `/qa/ask_level` route passes the wrong number of arguments and does not work.
- The PDF download and index routes accept unchecked file names and paths. Run this locally only; do not expose it to a network.

**Status:** Research prototype. The application was not run end to end for this documentation update, and no quality evaluation of its summaries or translations is recorded.
