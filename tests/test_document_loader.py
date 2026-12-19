import pytest
from app.document_loader import load_document

def test_txt_loader(tmp_path):
    p = tmp_path / "sample.txt"
    p.write_text("Hello RAG", encoding="utf-8")
    rows = load_document(p)
    assert rows[0]["text"] == "Hello RAG"
    assert rows[0]["source"] == "sample.txt"

def test_unsupported(tmp_path):
    p = tmp_path / "data.csv"
    p.write_text("a,b", encoding="utf-8")
    with pytest.raises(ValueError):
        load_document(p)
