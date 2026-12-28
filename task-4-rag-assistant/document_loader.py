from pathlib import Path


def load_documents(documents_dir):
    documents_dir = Path(documents_dir)
    documents = []
    for path in sorted(documents_dir.glob("*.txt")):
        text = path.read_text(encoding="utf-8").strip()
        if text:
            documents.append({
                "text": text,
                "source": path.name,
                "path": str(path),
            })
    if not documents:
        raise FileNotFoundError(f"No text documents found in {documents_dir}")
    return documents
