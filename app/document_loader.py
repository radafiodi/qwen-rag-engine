from pathlib import Path
from pypdf import PdfReader
from docx import Document

SUPPORTED = {".pdf", ".docx", ".txt"}

def load_document(path):
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED:
        raise ValueError(f"Unsupported file type: {suffix}")
    pages = []
    if suffix == ".pdf":
        for page_no, page in enumerate(PdfReader(str(path)).pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append({"text": text, "page": page_no})
    elif suffix == ".docx":
        doc = Document(str(path))
        text = "\\n".join(p.text for p in doc.paragraphs if p.text.strip())
        if text.strip():
            pages.append({"text": text, "page": None})
    else:
        text = path.read_text(encoding="utf-8", errors="replace")
        if text.strip():
            pages.append({"text": text, "page": None})
    return [{"text": p["text"], "page": p["page"], "source": path.name} for p in pages]
