# AI Co-worker Engine

## Request Flow

User
↓
Frontend (React / Next.js)
↓
FastAPI Orchestrator
↓
Safety Layer
↓
Director Agent
↓
NPC Agent
↓
RAG Retrieval
↓
Tool Execution
↓
LLM
↓
Response
↓
Memory Update

---

## Memory Architecture

Short-Term Memory

- conversation history
- current task
- active objectives

Storage:
Redis

---

Long-Term Memory

- rapport score
- learner preferences
- skill gaps
- prior decisions

Storage:
SQLite

---

## Retrieval Architecture

Source Documents

- simulation brief
- company documents
- persona files
- competency framework

↓

Chunking

↓

Embedding

↓

Vector Store

FAISS

↓

Top-K Retrieval

↓

Prompt Assembly

↓

NPC Response

---

## Tool Registry

Supported Tools

- KPI Calculator
- A/B Simulator
- Portfolio Export
- Fake Internal Knowledge Lookup

Tools are exposed through a unified interface and selected by the NPC Agent when required.

---

## Scalability

Each simulation contains:

- personas
- documents
- memory schema
- director rules

The engine remains unchanged.

Only configuration changes.

This allows reuse across multiple simulations.