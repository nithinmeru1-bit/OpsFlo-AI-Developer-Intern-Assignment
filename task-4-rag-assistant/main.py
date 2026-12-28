import json
from datetime import datetime, timezone
from pathlib import Path

from document_loader import load_documents
from chunking import chunk_documents
from embeddings import EmbeddingModel
from retriever import retrieve
from llm_handler import generate_grounded_answer
from vector_store import LocalVectorStore


BASE_DIR = Path(__file__).parent
DOCUMENTS_DIR = BASE_DIR / "documents"
VECTOR_DIR = BASE_DIR / "vector_db"
LOG_PATH = BASE_DIR / "logs" / "retrieval_logs.json"


def answer_question(question, k=3):
    documents = load_documents(DOCUMENTS_DIR)
    chunks = chunk_documents(documents)
    embedding_model = EmbeddingModel().fit(
        [chunk["text"] for chunk in chunks]
    )
    LocalVectorStore(VECTOR_DIR).add(chunks, embedding_model)
    retrieved = retrieve(question, chunks, embedding_model, k=k)

    max_score = retrieved[0]["score"] if retrieved else 0.0
    if max_score < 0.08:
        answer = (
            "Sufficient information is not available in the knowledge base."
        )
    else:
        answer = generate_grounded_answer(question, retrieved)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "query": question,
        "retrieved_chunks": retrieved,
        "generated_response": answer,
    }
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    existing = []
    if LOG_PATH.exists():
        existing = json.loads(LOG_PATH.read_text(encoding="utf-8"))
    existing.append(record)
    LOG_PATH.write_text(
        json.dumps(existing, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return record


def main():
    print("OpsFlo Maintenance RAG Assistant")
    print("Type 'exit' to quit.")
    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        record = answer_question(question)
        print("\nRetrieved chunks:")
        for index, chunk in enumerate(record["retrieved_chunks"], start=1):
            print(
                f"{index}. {chunk['source']} "
                f"(score={chunk['score']:.4f})"
            )
            print(f"   {chunk['text']}")
        print("\nGenerated answer:")
        print(record["generated_response"])


if __name__ == "__main__":
    main()
