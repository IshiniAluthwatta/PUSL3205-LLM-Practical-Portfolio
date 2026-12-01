import os
import glob
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

ROOT = Path(__file__).resolve().parent
DOCUMENTS_DIR = str(ROOT / "documents")
DB_DIR = str(ROOT / "chroma_db")
# Retained alias for compatibility with existing callers.
DATA_DIR = DOCUMENTS_DIR
EMBEDDING_MODEL = "qwen3-embedding:0.6b"


def ingest_documents(pdf_paths=None):
    """Load PDFs, split text and upsert chunks with stable IDs into ChromaDB."""
    if pdf_paths is None:
        os.makedirs(DATA_DIR, exist_ok=True)
        pdf_paths = sorted(glob.glob(os.path.join(DATA_DIR, "*.pdf")))

    # Avoid processing the same path twice within a single ingestion call.
    pdf_paths = list(dict.fromkeys(str(Path(path).resolve()) for path in pdf_paths))
    if not pdf_paths:
        raise ValueError("No PDF files found in the documents directory.")

    all_docs = []
    for path in pdf_paths:
        print(f"Loading: {os.path.basename(path)}...")
        loader = PyMuPDFLoader(path)
        docs = loader.load()
        for doc in docs:
            doc.metadata["source_file"] = os.path.basename(path)
        all_docs.extend(docs)

    # Preserve the chunking configuration used in the comparative experiment.
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ".", " ", ""]
    )
    chunks = text_splitter.split_documents(all_docs)
    chunks = [chunk for chunk in chunks if chunk.page_content.strip()]
    if not chunks:
        raise ValueError("No extractable PDF text found. Image-only pages may require OCR.")
    print(f"Created {len(chunks)} chunks from {len(pdf_paths)} PDF(s).")

    # Stable IDs allow unchanged chunks to be upserted instead of duplicated.
    page_positions = defaultdict(int)
    chunk_ids = []
    for chunk in chunks:
        source = chunk.metadata["source_file"]
        page = chunk.metadata.get("page", 0)
        key = (source, page)
        position = page_positions[key]
        page_positions[key] += 1
        identity = json.dumps(
            [source, page, position, chunk.page_content],
            ensure_ascii=False
        )
        chunk_ids.append(hashlib.sha256(identity.encode("utf-8")).hexdigest())

    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        ids=chunk_ids,
        persist_directory=DB_DIR
    )
    print(f"Successfully stored embeddings in '{DB_DIR}'.")
    print(f"Stored chunks: {len(vectorstore.get(include=[])['ids'])}")
    return vectorstore


if __name__ == "__main__":
    ingest_documents()
