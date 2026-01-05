# Agent Architecture Specification — E‑commerce Customer Support Agent

**Purpose:** Concise architecture spec for the ReAct-based agent using LangGraph, GPT-4o-mini LLMs, MCP-wrapped test tools, and the chosen infra: Python, FastAPI, FAISS, SQLite, Streamlit. This document is implementation-focused and non-verbose.

---

## 1. Overview ✅
- Pattern: **ReAct** (interleaved Thought / Action / Observation) run inside a LangGraph agent.
- Primary goal: reliably handle customer support flows (order lookup, returns, refunds, product search) while keeping privacy, audibility and testability.
- Deployment: **local** development and testing (no Docker requirement).

---

## 2. High-level components 🔧
- **Frontend (Streamlit UI)** — user interface for chats and agent actions.
- **LangGraph Orchestrator** — agent graph, nodes, and wiring.
  - `llm_react` node: LLM-based reasoning & action emitter.
  - Tool nodes: MCP-wrapped mock services (Order, Product, Pricing, Identity, Payments, FAQ, Validator, Escalation, Memory, Logging).
  - Memory node: handles LRU (hot), FAISS (semantic), SQLite (canonical & audit).
- **LLM**: GPT-4o-mini (for reasoning & summarization).
- **MCP Test Servers**: FastAPI lightweight mocks exposing POST /invoke contract.
- **Observability**: Logging & metrics (Prometheus/JSON logs) captured by Logging node.

---

## 3. Component diagram (Mermaid) 🧭
```mermaid
flowchart LR
  User[User (Streamlit)] -->|HTTP/WebSocket| UI[Streamlit UI]
  UI -->|message| LangGraph[LangGraph Agent]
  LangGraph --> LLM[LLM (GPT-4o-mini)]
  LangGraph --> MCP_Order[Order (MCP)]
  LangGraph --> MCP_Product[Product Search (MCP)]
  LangGraph --> MCP_Pricing[Pricing/Calculator (MCP)]
  LangGraph --> MCP_Identity[Identity (MCP)]
  LangGraph --> MCP_Payments[Payments (MCP)]
  LangGraph --> MCP_FAQ[FAQ (MCP)]
  LangGraph --> MCP_Validator[Validator (MCP)]
  LangGraph --> MCP_Escalation[Escalation (MCP)]
  LangGraph --> Memory[Memory Node]
  Memory --> LRU[LRU Cache (Python)]
  Memory --> FAISS[FAISS (Vector Store)]
  Memory --> SQLite[SQLite (Persistent Store)]
  LangGraph --> Logging[Logging & Observability]
```

---

## 4. Typical sequence (Order lookup) — Mermaid Sequence 📜
```mermaid
sequenceDiagram
  participant U as User
  participant UI as Streamlit
  participant A as LangGraph (LLM/ReAct)
  participant M as Memory
  participant O as Order (MCP)
  participant V as Validator
  participant L as Logging

  U->>UI: "Where is my order 12345?"
  UI->>A: user message + context
  A->>M: read_context(user_id)
  A->>A: Thought: plan -> Action: order_status({order_id:12345})
  A->>O: order_status
  O-->>A: Observation {status: shipped, eta}
  A->>V: validate(order_status)
  V-->>A: {valid:true}
  A->>L: log_trace(...)
  A-->>UI: Final Answer: "Order #12345 shipped; ETA ..."
```

---

## 5. Memory & Token Budget Strategy 🧠
- Short-term: LRU cache for last N turns (fast reads, TTL ~24h).
- Semantic: FAISS vector search (top-K) for relevant long-term mems.
- Persistent: SQLite for canonical facts, summaries, audit logs.
- Retrieval flow: include last M session turns + top-K FAISS results; if tokens exceed budget, run summarization and compact.

---

## 6. Integration & Contracts ⚙️
- MCP common contract: POST /invoke {action, args, meta} -> {status, result, error?, trace}
- Timeouts & retries: default timeout 3000ms, 2 retries on transient (5xx/timeout) with backoff; no 4xx retries unless idempotent.
- Idempotency: support idempotency_key for side-effect actions (create_refund, create_return).

---

## 7. Error handling & escalation 🚨
- On action failure: try up to 2 retries, then
  - If critical or repeated, call `escalation` node with ReAct trace.
  - For ambiguous data, ask clarifying question to user and avoid irreversible steps.
- Human-in-loop: require human confirmation for high-value refunds above `ESCALATION_THRESHOLD`.

---

## 8. Security & Privacy 🔒
- PII minimization: only store hashed IDs and last4 where necessary.
- Gate destructive actions behind identity verification (Identity node) and require explicit user confirmation.
- Provide `forget` API to remove user's memories from FAISS and SQLite.

---

## 9. Observability & Testing 🧪
- Mocks: FastAPI MCP servers with `/configure` to seed scenarios (happy, flaky, permission-denied, low-confidence).
- Tests: unit tests for LangGraph nodes, integration tests against running mock MCP servers, scenario tests (end-to-end flows).
- Metrics: monitor LLM usage, tool success rates, memory hit/miss, escalation rates.

---

## 10. Implementation checklist ✅
1. Scaffold LangGraph graph with `llm_react` and tool nodes (MCP endpoints configured).  
2. Implement FastAPI mock MCP servers for High‑priority tools (order, product, pricing, identity, payments, faq, validator, escalation, memory, logging).  
3. Implement Memory node (LRU + FAISS + SQLite) and summarization worker.  
4. Add Streamlit UI and wire to LangGraph agent.  
5. Add logging/tracing and scenario-based tests.  
6. Add privacy/retention policies and `forget` support.  

---

## 11. Next steps ✨
- Scaffold LangGraph client stubs & FastAPI mock MCP servers (I can do this next).  
- Draft example unit and integration tests for one core flow (order→return→refund).

---

*Version 0.1 — concise architecture spec.*
