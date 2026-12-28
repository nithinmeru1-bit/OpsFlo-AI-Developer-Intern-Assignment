import json
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity


class LocalVectorStore:
    def __init__(self, persistence_dir):
        self.persistence_dir = Path(persistence_dir)
        self.persistence_dir.mkdir(parents=True, exist_ok=True)
        self.file_path = self.persistence_dir / "maintenance_vectors.json"

    def add(self, chunks, embedding_model):
        vectors = embedding_model.transform(
            [chunk["text"] for chunk in chunks]
        )
        payload = []
        for chunk, row in zip(chunks, vectors):
            payload.append({
                "text": chunk["text"],
                "source": chunk["source"],
                "path": chunk["path"],
                "vector": row.toarray().tolist(),
            })
        self.file_path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def load(self):
        if not self.file_path.exists():
            return []
        return json.loads(self.file_path.read_text(encoding="utf-8"))
