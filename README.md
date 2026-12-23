# Bright Future Academy Help Desk Chatbot

A FastAPI chatbot that answers student questions using Llama 3.2 (1B) on Ollama.

## Run
1. Start Ollama and make sure `llama3.2:1b` is downloaded.
2. Set `LLM_BASE_URL`, `LLM_API_KEY` and `LLM_MODEL` in `.env`.
3. Run:

```
pip install -r requirements.txt
uvicorn app.main:app --reload --env-file .env
```

## Test
```
python eval.py
```

## Results
- Prompt v1: 0.90 (9/10), passed
- Prompt v2 (wrong fees): 0.70 (7/10), failed as expected