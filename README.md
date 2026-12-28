# OpsFlo AI Developer Intern Assignment

This repository implements a maintenance complaint agent and a retrieval-augmented assistant for maintenance questions.

## Selected Tasks

- Task 1: Intelligent Maintenance Agent
- Task 4: Retrieval-Based AI Assistant (RAG)

## Technology

- Python
- SQLite
- scikit-learn TF-IDF embeddings
- Optional OpenAI-compatible LLM API

## Setup

```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
```

The projects run without API credentials. To enable LLM-generated RAG answers, set `LLM_API_KEY` in `.env`.

## Task 1

```powershell
cd task-1-maintenance-agent
python main.py "Motor wiring is damaged"
python main.py "Conveyor belt is making noise"
python main.py "Temperature sensor is not responding"
python main.py "Machine has stopped due to overheating"
python main.py --list
```

Details: [Task 1 README](task-1-maintenance-agent/README.md)

## Task 4

```powershell
cd task-4-rag-assistant
python main.py
```

Details: [Task 4 README](task-4-rag-assistant/README.md)

## Repository Documentation

- [Assumptions](documentation/assumptions.md)
- [Trade-offs](documentation/tradeoffs.md)
- [Production improvements](documentation/production_improvements.md)
