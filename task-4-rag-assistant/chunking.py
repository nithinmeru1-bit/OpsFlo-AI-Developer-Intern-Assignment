def chunk_document(document, chunk_size=500, chunk_overlap=50):
    text = " ".join(document["text"].split())
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append({
            "text": text[start:end].strip(),
            "source": document["source"],
            "path": document["path"],
        })
        if end == len(text):
            break
        start = end - chunk_overlap
    return chunks


def chunk_documents(documents, chunk_size=500, chunk_overlap=50):
    all_chunks = []
    for document in documents:
        all_chunks.extend(
            chunk_document(document, chunk_size, chunk_overlap)
        )
    return all_chunks
