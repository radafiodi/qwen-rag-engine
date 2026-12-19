import pytest
from app.chunking import chunk_text

def test_empty():
    assert chunk_text("") == []

def test_overlap():
    assert chunk_text("one two three four five", 3, 1) == [
        "one two three", "three four five"
    ]

def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text("a b", 2, 2)
