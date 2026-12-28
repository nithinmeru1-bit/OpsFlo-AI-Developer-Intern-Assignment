from sklearn.metrics.pairwise import cosine_similarity


def retrieve(query, chunks, embedding_model, k=3):
    if not chunks:
        return []
    query_vector = embedding_model.transform([query])
    candidate_vectors = embedding_model.transform(
        [chunk["text"] for chunk in chunks]
    )
    scores = cosine_similarity(query_vector, candidate_vectors)[0]
    ranked = sorted(
        zip(chunks, scores),
        key=lambda item: item[1],
        reverse=True,
    )
    return [
        {"text": chunk["text"], "source": chunk["source"], "score": float(score)}
        for chunk, score in ranked[:k]
    ]
