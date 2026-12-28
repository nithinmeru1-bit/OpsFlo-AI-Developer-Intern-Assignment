# Task 4: Retrieval-Based AI Assistant

This RAG application loads maintenance documents, splits them into overlapping chunks, creates TF-IDF embeddings, stores a local vector-style index, retrieves relevant chunks with cosine similarity, and generates an answer constrained to retrieved context.

An optional `LLM_API_KEY` enables an OpenAI-compatible chat completion model. Without a key, the application returns a deterministic context-grounded summary extracted from retrieved chunks.

## Run

```powershell
cd task-4-rag-assistant
python main.py
```

Example questions:

- What should happen if the conveyor belt vibrates?
- How do I prepare for repairs?
- What should I do if the motor overheats?
- What is the recommended procedure for sensor calibration?
- Who invented the telephone?
