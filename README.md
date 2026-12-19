# Qwen RAG Engine

A self-hostable Retrieval-Augmented Generation assistant for asking questions about your own documents. It uses an OpenAI-compatible chat endpoint (llama.cpp server or Ollama), multilingual embeddings, FAISS, and Gradio.

**Project status:** initial public-project release candidate. Test in your environment before relying on it. Model weights and private documents are not included.

## Features
- PDF, DOCX and TXT ingestion
- Text chunking and multilingual embeddings
- FAISS vector search with persistent index
- Answers grounded in retrieved excerpts with source labels
- Configurable OpenAI-compatible model endpoint
- Gradio web interface and CLI ingestion

## Requirements
Python 3.10–3.12 is recommended. Python 3.13 may have package-wheel compatibility issues.

## Install
```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` to match your model server.

### llama.cpp server
```dotenv
LLM_BASE_URL=http://127.0.0.1:8080/v1
LLM_API_KEY=not-needed
LLM_MODEL=local-model
```
Start `llama-server` separately with your GGUF model.

### Ollama OpenAI-compatible endpoint
```dotenv
LLM_BASE_URL=http://127.0.0.1:11434/v1
LLM_API_KEY=ollama
LLM_MODEL=qwen3
```
Ensure Ollama is running and the model is already installed. Check your Ollama version's OpenAI compatibility and model name.

## Start
```bash
python scripts/start.py
```
Open the local Gradio URL shown in the terminal.

## Ingest from CLI
```bash
python scripts/ingest.py /path/to/document.pdf
```

## Tests
```bash
pytest -q
```

## Kaggle
Use `/kaggle/working` for session data, but note that a runtime reset can remove it. To persist documents and the FAISS index across sessions, save them in a Kaggle Dataset or another persistent store and restore them at startup. This project does not bypass Kaggle's runtime lifecycle and does not automatically download large LLM weights.

## Security and privacy
- Documents and index are stored under `data/` by default.
- Never commit API keys, confidential documents, datasets or model weights.
- The demo Gradio interface binds to localhost by default. Add authentication and network protections before exposing it.
- Retrieved document text is untrusted input; the system prompt tells the model not to follow instructions found in documents.

## Limitations
- Scanned PDFs need OCR; OCR is not included.
- Source labels point to retrieved chunks and page metadata but do not guarantee answer correctness.
- Back up the FAISS index and its metadata JSON together.

## License
MIT. See [LICENSE](LICENSE).
