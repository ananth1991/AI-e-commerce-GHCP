# MCP Spec — Memory Store

Purpose: Short-term context storage for user sessions and preferences used in tests.

Endpoints: POST /invoke, GET /health, POST /configure, GET /state

Actions:
- read_context({user_id, window=10}) -> {context:[{turn, timestamp, data}]}
- write_context({user_id, entry}) -> {status}
- clear_context({user_id}) -> {status}

Behavior:
- In-memory store (optionally backed by SQLite/Redis); redact PII by default in stored entries.
- Support TTL and max-size per user.

Failure modes:
- storage_full, malformed_entry, intermittent_error

Response:
- {status:"ok"|"error", result:{...}, trace:{...}}

Port suggestion: 8009
Notes: Provide test hooks to pre-seed context and inspect stored entries for assertions.