# Chatbot with Memory

A compact conversational assistant that keeps session history, extracts simple preferences, and summarizes older messages.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000. API docs are at `/docs`; health check is `/health`.

## Notes

This is a portfolio starter with a working UI and local demo API. Review the limitations below before presenting it as production-ready.

This demo uses simple phrase extraction and local in-memory session history. It does not call an LLM or persist data across restarts.
