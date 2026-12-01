import os
from pathlib import Path
import streamlit as st
from ingest import ingest_documents, DOCUMENTS_DIR
from multilingual_rag import LANGUAGES, MODES, ask_multilingual

st.set_page_config(page_title="University Academic Knowledge Assistant", page_icon="🎓", layout="centered")

st.title("🎓 University Academic Knowledge Assistant")
st.caption("Multilingual RAG Assistant — Ask questions about the supplied academic PDFs in English, Sinhala or Tamil.")

# Sidebar for PDF uploads and Cross-Lingual RAG controls
with st.sidebar:
    st.header("🌐 Multilingual RAG Settings")
    selected_language = st.selectbox(
        "Query & Response Language",
        options=LANGUAGES,
        index=0,
        help="Select the language of your question and desired response."
    )

    # English uses direct retrieval; non-English supports comparing direct vs. translated
    available_modes = ("direct",) if selected_language == "English" else MODES
    selected_mode = st.radio(
        "Retrieval Mode",
        options=available_modes,
        index=0,
        format_func=lambda m: (
            "Direct (Multilingual Embedding)"
            if m == "direct"
            else "Translated (English Query Translation)"
        ),
        help="Compare direct multilingual query embeddings against English-translated query retrieval."
    )

    st.divider()
    st.header("📄 Knowledge Base")
    uploaded_files = st.file_uploader(
        "Upload University PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process & Index PDFs", type="primary"):
        if uploaded_files:
            with st.spinner("Extracting text and updating ChromaDB..."):
                os.makedirs(DOCUMENTS_DIR, exist_ok=True)
                saved_paths = []
                try:
                    for uploaded_file in uploaded_files:
                        name = uploaded_file.name
                        if (not name or name != Path(name).name or "/" in name
                                or "\\" in name or ":" in name
                                or Path(name).suffix.lower() != ".pdf"):
                            raise ValueError("Invalid PDF filename.")
                        file_path = Path(DOCUMENTS_DIR) / name
                        if file_path.exists():
                            st.warning(f"Skipped existing file: {name}")
                            continue
                        content = uploaded_file.getvalue()
                        if b"%PDF-" not in content[:1024]:
                            raise ValueError(f"Invalid PDF signature: {name}")
                        with file_path.open("xb") as f:
                            f.write(content)
                        saved_paths.append(str(file_path))
                    if saved_paths:
                        ingest_documents(saved_paths)
                        st.success(f"Ingestion completed for {len(saved_paths)} new PDF(s).")
                    else:
                        st.info("No new PDFs to index. Use the CLI to rebuild the index if needed.")
                except Exception as exc:
                    st.error(f"PDF processing failed: {exc}")
                    st.warning("Files already saved may need to be reviewed before rebuilding the index.")
        else:
            st.warning("Please select at least one PDF file first.")

    # Show available source files (not a verified index inventory)
    if os.path.exists(DOCUMENTS_DIR):
        existing_pdfs = [f for f in os.listdir(DOCUMENTS_DIR) if f.lower().endswith(".pdf")]
        if existing_pdfs:
            st.subheader("Available Source PDFs:")
            for pdf in existing_pdfs:
                st.markdown(f"- `{pdf}`")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and "meta" in message:
            meta = message["meta"]
            with st.expander("🔍 Retrieval Details, Timing & Sources"):
                st.markdown(
                    f"**Language:** `{meta['language']}` | "
                    f"**Mode:** `{meta['mode']}` | "
                    f"**Total Latency:** `{meta['timing']['total_ms']} ms` "
                    f"(Retrieval: `{meta['timing']['retrieval_ms']} ms`, Generation: `{meta['timing']['generation_ms']} ms`)"
                )
                st.markdown(f"**Query Sent to Vector Store:** `{meta['retrieval_query']}`")
                if meta["sources"]:
                    st.divider()
                    for i, src in enumerate(meta["sources"], 1):
                        st.markdown(f"**{i}. {src['source_file']} (Page {src['page']})**")
                        st.caption(src["snippet"] + "...")

# Dynamic input placeholder based on selected language
placeholders = {
    "English": "Ask your university question in English...",
    "Sinhala": "ඔබේ විශ්වවිද්‍යාල ප්‍රශ්නය සිංහලෙන් අසන්න...",
    "Tamil": "உங்கள் பல்கலைக்கழக கேள்வியை தமிழில் கேளுங்கள்..."
}

if prompt := st.chat_input(placeholders[selected_language]):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner(f"Retrieving ({selected_mode}) and generating response in {selected_language}..."):
            try:
                result = ask_multilingual(
                    question=prompt,
                    language=selected_language,
                    mode=selected_mode
                )
                answer = result["answer"]
                st.markdown(answer)

                with st.expander("🔍 Retrieval Details, Timing & Sources"):
                    st.markdown(
                        f"**Language:** `{result['language']}` | "
                        f"**Mode:** `{result['mode']}` | "
                        f"**Total Latency:** `{result['timing']['total_ms']} ms` "
                        f"(Retrieval: `{result['timing']['retrieval_ms']} ms`, Generation: `{result['timing']['generation_ms']} ms`)"
                    )
                    st.markdown(f"**Query Sent to Vector Store:** `{result['retrieval_query']}`")
                    if result["sources"]:
                        st.divider()
                        for i, src in enumerate(result["sources"], 1):
                            st.markdown(f"**{i}. {src['source_file']} (Page {src['page']})**")
                            st.caption(src["snippet"] + "...")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "meta": {
                        "language": result["language"],
                        "mode": result["mode"],
                        "retrieval_query": result["retrieval_query"],
                        "timing": result["timing"],
                        "sources": result["sources"]
                    }
                })
            except FileNotFoundError as e:
                st.error(str(e))
            except Exception as e:
                st.error(f"Error processing query: {e}")