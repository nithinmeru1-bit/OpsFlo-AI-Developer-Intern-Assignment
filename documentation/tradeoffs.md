# Trade-offs

- Keyword classification is fast and auditable but less general than a trained or LLM classifier.
- TF-IDF retrieval is installed with the project and works offline, but it is less semantically flexible than a transformer embedding model.
- The local vector payload demonstrates persistence without requiring a separate database service.
- API-based generation improves natural-language answers but introduces cost and availability dependencies.
