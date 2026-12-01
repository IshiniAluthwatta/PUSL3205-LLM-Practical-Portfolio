"""Lab 05: direct and translation-assisted cross-lingual retrieval experiments."""
import time
import logging
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rag_pipeline import TOP_K, LLM_MODEL, retrieve, answer_from_context

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

LANGUAGES = ('English', 'Sinhala', 'Tamil')
MODES = ('direct', 'translated')


def translate_query(question: str, language: str) -> str:
    """Translate non-English questions into English using a justified approach.
    Keep codes, numbers and named entities; return original English unchanged.
    Log actual translations and check fidelity with a competent language reviewer.
    """
    if language not in LANGUAGES:
        raise ValueError(f"Unsupported language '{language}'. Must be one of {LANGUAGES}.")

    # Return original English unchanged
    if language == 'English':
        return question.strip()

    prompt = ChatPromptTemplate.from_template(
        """Translate the following {language} university query into clear, accurate English for academic document search.
Strict Rules:
- Preserve all module codes (e.g., CS101.3, MA301.3), numbers, GPAs, dates, and proper nouns exactly as written.
- Output ONLY the translated English query with no explanations, quotes, or extra commentary.

{language} Query: {question}
English Translation:"""
    )
    llm = ChatOllama(
    model=LLM_MODEL,
    temperature=0.0,
    num_ctx=4096,
    num_predict=64,
    keep_alive="15m",
    client_kwargs={"timeout": 120.0}
)
    chain = prompt | llm | StrOutputParser()

    translated = chain.invoke({"language": language, "question": question}).strip()
    if not translated:
        raise ValueError("Translation returned an empty query.")
    # Log actual translations for human fidelity verification
    logger.info(f"[Translation | {language} -> English] '{question}' => '{translated}'")
    return translated


def search(question: str, language: str, mode: str = 'direct', k: int = TOP_K):
    """Compare direct query embeddings with English-translated queries.
    Keep corpus, chunking, embedding model and k constant. Return retrieved
    documents plus the actual query used for retrieval.
    """
    if language not in LANGUAGES:
        raise ValueError(f"Unsupported language '{language}'. Must be one of {LANGUAGES}.")
    if mode not in MODES:
        raise ValueError(f"Unsupported mode '{mode}'. Must be one of {MODES}.")

    if not question.strip():
        raise ValueError("Question must not be empty.")

    if mode == 'direct':
        retrieval_query = question.strip()
    else:
        retrieval_query = translate_query(question, language)

    docs = retrieve(retrieval_query, k=k)
    return docs, retrieval_query


def ask_multilingual(question: str, language: str, mode: str = 'direct', k: int = TOP_K):
    """Retrieve using selected mode and generate an answer for the original
    question in the requested language. Return answer, sources, retrieval query
    and timing. Do not claim language quality until evaluated.
    """
    start_time = time.perf_counter()

    retrieval_start = time.perf_counter()
    docs, retrieval_query = search(question, language, mode=mode, k=k)
    retrieval_latency_ms = round((time.perf_counter() - retrieval_start) * 1000, 2)

    gen_start = time.perf_counter()
    answer = answer_from_context(question, docs, response_language=language)
    generation_latency_ms = round((time.perf_counter() - gen_start) * 1000, 2)

    total_latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

    sources = [
        {
            "source_file": doc.metadata.get("source_file", doc.metadata.get("source", "Unknown")),
            "page": doc.metadata.get("page", 0) + 1,
            "snippet": doc.page_content[:200]
        }
        for doc in docs
    ]

    return {
        "question": question,
        "language": language,
        "mode": mode,
        "retrieval_query": retrieval_query,
        "answer": answer,
        "sources": sources,
        "timing": {
            "retrieval_ms": retrieval_latency_ms,
            "generation_ms": generation_latency_ms,
            "total_ms": total_latency_ms
        }
    }


if __name__ == "__main__":
    # Quick smoke test
    sample_q = "පරිගණක විද්‍යා උපාධියේ ප්‍රධාන විෂයයන් මොනවාද?"
    res = ask_multilingual(sample_q, language="Sinhala", mode="translated")
    print("Retrieval Query:", res["retrieval_query"])
    print("Answer:", res["answer"])
    print("Timing:", res["timing"])