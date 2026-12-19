import gradio as gr
from app.rag_engine import RAGEngine
from app.config import settings

_engine = None

def engine():
    global _engine
    if _engine is None:
        _engine = RAGEngine()
    return _engine

def ingest(file):
    if file is None:
        return "Select a PDF, DOCX, or TXT file."
    try:
        count = engine().ingest_file(file)
        return f"Indexed {count} text chunk(s)."
    except Exception as exc:
        return f"Indexing failed: {type(exc).__name__}: {exc}"

def ask(question):
    try:
        return engine().ask(question)
    except Exception as exc:
        return f"Request failed: {type(exc).__name__}: {exc}", ""

def build_app():
    with gr.Blocks(title="Qwen RAG Engine") as demo:
        gr.Markdown("# Qwen RAG Engine\\nAsk questions about your indexed documents.")
        with gr.Tab("Documents"):
            file = gr.File(label="Upload document", file_types=[".pdf", ".docx", ".txt"],
                           type="filepath")
            btn = gr.Button("Index document")
            status = gr.Textbox(label="Status", interactive=False)
            btn.click(ingest, inputs=file, outputs=status)
        with gr.Tab("Ask"):
            question = gr.Textbox(label="Question", lines=3)
            btn = gr.Button("Ask", variant="primary")
            answer = gr.Markdown()
            sources = gr.Textbox(label="Retrieved sources", lines=8, interactive=False)
            btn.click(ask, inputs=question, outputs=[answer, sources])
            question.submit(ask, inputs=question, outputs=[answer, sources])
        gr.Markdown("Uploaded files and index are stored in the configured data directory.")
    return demo

def launch():
    build_app().launch(server_name=settings.server_name, server_port=settings.server_port)
