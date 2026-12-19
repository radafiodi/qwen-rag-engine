# Installation – svenska

1. Installera Python 3.10–3.12.
2. Starta en llama.cpp-server eller Ollama separat.
3. Skapa och aktivera en virtuell miljö:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
   I Windows PowerShell: `.venv\\Scripts\\Activate.ps1`.
4. Ändra `.env` så att `LLM_BASE_URL`, `LLM_API_KEY` och `LLM_MODEL` stämmer med din server.
5. Starta gränssnittet:
   ```bash
   python scripts/start.py
   ```
6. Ladda upp PDF, DOCX eller TXT under Documents och välj Index document. Ställ frågor under Ask.

## Kaggle
Filer i `/kaggle/working` kan försvinna när en session återställs. Spara dokument och index i en Kaggle Dataset eller annan beständig lagring om de ska återanvändas. Paket kan också behöva installeras på nytt i en ny runtime.
