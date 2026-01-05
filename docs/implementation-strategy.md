# Implementation Strategy — ReAct E‑commerce Agent

**Purpose:** Practical, phased implementation plan to build the agent incrementally (Phase 0–4). Each phase includes deliverables, acceptance criteria, tests, and risk mitigations.

## Phase 0 — Scaffold & Test Infrastructure (foundation)
- Deliverables: MCP mock template, test harness (pytest), logging/tracing pipeline, validator stub, CI smoke test.
- Acceptance: /invoke contract validated; test harness runs mocks and basic integration tests.
- Tests: unit tests for mock handlers; CI job that starts mocks and runs a basic end-to-end scenario.
- Risk mitigation: keep mocks minimal and deterministic; add scenario seeding.

## Phase 1 — One Tool + ReAct Agent (MVP)
- Deliverables: MCP client for **Order Service**, `llm_react` node, simple Streamlit UI, basic LRU cache stub.
- Acceptance: single-turn order lookup works end-to-end with trace logging; unit + integration tests pass.
- Tests: order lookup happy path, missing order, and permission denied scenarios.

## Phase 2 — Add 2 Tools + Short-term Memory (multi-turn)
- Deliverables: add **Product Search** and **Pricing**, LRU session memory, multi-turn handling in agent, validator checks.
- Acceptance: multi-turn scenario across 3 tools (search → price calc → confirm) succeeds; memory recall verified across turns.
- Tests: scripted multi-turn scenarios, memory hit/miss assertions.

## Phase 3 — Add 2 Tools + Long-term Memory (complex flows)
- Deliverables: add **Payments** and **FAQ** (or Identity+Payments), FAISS + SQLite memory, summarization/compaction, escalation flow.
- Acceptance: complex end-to-end (return → verify identity → refund or escalate) completes; summaries stored and retrievable.
- Tests: scenario tests for refund gating, insufficient funds, and forget requests.

## Phase 4 — Advanced Features & Hardening
- Deliverables: planner/decomposer, human-in-loop UI, stress tests, SLO monitoring, cost optimizations.
- Acceptance: passes stress and SLO tests; advanced workflows automated and audited.
- Tests: load tests, long scenario regressions, monitoring alarms.

## Cross‑phase requirements
- Always: idempotency for side effects, validator checks before irreversible actions, PII redaction, trace logging, and deterministic mocks for tests.
- Retry policy: 2 retries on transient errors, exponential backoff; no 4xx retries unless safe.

## Milestones & Estimates (example)
- Phase 0: 1 week; Phase 1: 1–2 weeks; Phase 2: 2–3 weeks; Phase 3: 2–4 weeks; Phase 4: ongoing improvements.

## Acceptance checklist (for each phase)
- Unit tests and integration tests covering happy/failure paths ✅
- Reproducible CI scenario with deterministic seeds ✅
- Traces and metrics emitted to logging node ✅

---

**Next step:** pick the first phase to implement (I recommend Phase 0 now); I can scaffold the MCP mock template and CI job next.