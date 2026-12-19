import argparse
from app.rag_engine import RAGEngine

def main():
    parser = argparse.ArgumentParser(description="Index a PDF, DOCX, or TXT file")
    parser.add_argument("file")
    args = parser.parse_args()
    print(f"Indexed {RAGEngine().ingest_file(args.file)} chunk(s)")

if __name__ == "__main__":
    main()
