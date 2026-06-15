# AI Co-worker Engine

AI Co-worker Engine for HRM Talent & Leadership Development simulations.

## Architecture

User
→ Frontend
→ Orchestration Layer
→ Director Agent
→ NPC Agent
→ Tools / RAG
→ LLM
→ Response

## Features

- Persistent NPC personas
- Conversation memory
- Rapport score tracking
- Director / Supervisor agent
- Retrieval Augmented Generation
- Tool registry
- Safety guardrails

## Example NPCs

- Gucci Group CEO
- Gucci Group CHRO
- Regional Employer Branding Manager

## Tech Stack

- FastAPI
- Claude Sonnet
- Redis
- FAISS
- SQLite

## Evaluation Metrics

- Persona consistency
- Task completion rate
- Hint success rate
- Response latency