import os
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from ingest import DB_DIR, EMBEDDING_MODEL
LLM_MODEL = "llama3.2:3b"
TOP_K = 5  # Required for Recall@5 evaluation

def get_vectorstore():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    return Chroma(persist_directory=DB_DIR, embedding_function=embeddings)

def retrieve(query: str, k: int = TOP_K):
    """Retrieves top-k documents from ChromaDB for a given query string."""
    if not os.path.exists(DB_DIR):
        raise FileNotFoundError(f"Vector DB not found at '{DB_DIR}'. Run ingest.py first.")
    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": k})
    return retriever.invoke(query)

def format_docs(docs):
    formatted = []
    for doc in docs:
        source = doc.metadata.get("source_file", doc.metadata.get("source", "Unknown"))
        page = doc.metadata.get("page", 0) + 1
        formatted.append(f"[Source: {source}, page {page}]\n{doc.page_content}")
    return "\n\n---\n\n".join(formatted)

def answer_from_context(question: str, docs, response_language: str = "English") -> str:
    """Generates a grounded answer in the requested language from retrieved documents."""
    if not docs:
        return "Insufficient context retrieved to answer the question."

    context = format_docs(docs)
    template = """You are a University AI Assistant. Answer the user's question strictly using the provided context from university documents.
Rules:
1. Respond in {language}.
2. Do NOT invent information. If the context does not contain the answer, state clearly in {language} that the provided documents do not contain enough information.
3. Preserve exact module codes (e.g., CS303.3), numbers, and proper nouns, and cite the source filename and page number.

Context:
{context}

Question: {question}

Answer ({language}):"""

    prompt = ChatPromptTemplate.from_template(template)
    llm = ChatOllama(
    model=LLM_MODEL,
    temperature=0.0,
    num_ctx=4096,
    num_predict=128,
    keep_alive="15m",
    client_kwargs={"timeout": 120.0}
)
    chain = prompt | llm | StrOutputParser()

    return chain.invoke({
        "context": context,
        "question": question,
        "language": response_language
    }).strip()

def cli_loop(response_language: str = "English") -> None:
    """Runs an interactive command-line question-answering loop."""
    print("University AI Assistant CLI")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            question = input("Ask a question: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting CLI. Goodbye!")
            break

        if not question:
            continue

        if question.lower() in {"exit", "quit"}:
            print("Exiting CLI. Goodbye!")
            break

        try:
            docs = retrieve(question, k=TOP_K)
            answer = answer_from_context(
                question=question,
                docs=docs,
                response_language=response_language,
            )
            print(f"\nAnswer:\n{answer}\n")
        except FileNotFoundError as exc:
            print(f"\nError: {exc}\n")
        except Exception as exc:
            print(f"\nAn error occurred while processing your question: {exc}\n")


if __name__ == "__main__":
    cli_loop()