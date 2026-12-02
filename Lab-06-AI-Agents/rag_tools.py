from pathlib import Path
import sys
import importlib.util

# Resolve Lab 05 directory using Path(__file__)
CURRENT_DIR = Path(__file__).resolve().parent
LAB05_DIR = CURRENT_DIR.parent / "Lab-05-RAG-Architecture"
LAB05_DB_DIR = LAB05_DIR / "chroma_db"


def _load_lab05_rag():
    """Import the existing Lab 05 pipeline, not an unrelated module."""
    expected = LAB05_DIR / "rag_pipeline.py"
    if not expected.is_file():
        raise FileNotFoundError(f"Lab 05 pipeline not found at '{expected}'.")
    if str(LAB05_DIR) not in sys.path:
        sys.path.insert(0, str(LAB05_DIR))
    spec = importlib.util.find_spec("rag_pipeline")
    if spec is None or not spec.origin or Path(spec.origin).resolve() != expected.resolve():
        raise ImportError("Unexpected rag_pipeline module location.")
    import rag_pipeline as lab05_rag
    return lab05_rag.retrieve, lab05_rag.format_docs


def rag_search(query: str | None, k: int = 5) -> str:
    """
    Retrieve top-k chunks from Lab 05 ChromaDB and format them with
    source filename and 1-based page number. Never invent information.
    """
    if not isinstance(query, str) or not query.strip():
        return "Error: Search query cannot be empty."

    clean_query = query.strip()
    if type(k) is not int or not 1 <= k <= 5:
        return "Error: Retrieval limit must be an integer between 1 and 5."

    if not LAB05_DIR.is_dir():
        return f"Error: Lab 05 directory not found at '{LAB05_DIR}'."

    if not LAB05_DB_DIR.is_dir():
        return f"Error: ChromaDB database not found at '{LAB05_DB_DIR}'."

    try:
        retrieve_fn, format_docs_fn = _load_lab05_rag()
        docs = retrieve_fn(clean_query, k=k)
    except FileNotFoundError as exc:
        return f"Error: Missing RAG database - {exc}"
    except Exception as exc:
        return f"Error: Retrieval failed - {exc}"

    if not docs:
        return "No relevant documents found in the Lab 05 knowledge base."

    # Keep page-level citations truthful; never default a missing page to page 1.
    try:
        sources = []
        for doc in docs:
            meta = getattr(doc, "metadata", {}) or {}
            src = meta.get("source_file") or meta.get("source")
            page = meta.get("page")
            if not src or not isinstance(page, int) or isinstance(page, bool) or page < 0:
                return "Error: Retrieved document has incomplete source or page metadata."
            sources.append(f"{src} (page {page + 1})")
        formatted_context = format_docs_fn(docs)
        unique_sources = ", ".join(dict.fromkeys(sources))
        return (
            f"Retrieved {len(docs)} chunks | Sources: {unique_sources}\n\n"
            f"{formatted_context}"
        )
    except Exception as exc:
        return f"Error: Context formatting failed - {exc}"
