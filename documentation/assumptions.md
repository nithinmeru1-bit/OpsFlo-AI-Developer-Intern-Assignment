# Assumptions

- Task 1 uses a deterministic, explainable keyword and priority baseline rather than an external LLM.
- Task 1 priority rules are deliberately conservative: safety hazards and stopped equipment are High.
- Task 4 uses a local TF-IDF embedding index as a dependency-light implementation, with optional OpenAI-compatible generation.
- Unsupported questions are rejected when retrieval similarity is below the configured threshold.
