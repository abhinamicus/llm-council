# Minimal LLM Council

A minimal, production-grade LLM Council system in Python.

## Features
- 3 LLM agents generate answers
- 2 LLM judges compare answers using a rubric
- Judges output a structured Decision Object (confidence, risks, citations)
- Safety gating for all outputs
- Audit log for every action
- Ready for GitHub and HuggingFace deployment

## Quickstart
1. Install dependencies: `pip install -r requirements.txt`
2. Run the council: `python council.py`

## Structure
- `council.py`: Main orchestrator
- `agent.py`: Agent logic
- `judge.py`: Judge logic and rubric
- `safety.py`: Safety gating
- `audit.py`: Audit logging
- `decision.py`: Decision Object schema

## Deployment
- Push to GitHub as a public repo
- Prepare for HuggingFace Spaces (see HuggingFace docs)

---
Replace any placeholder API keys or models with your own before production use.
