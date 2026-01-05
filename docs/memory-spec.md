# Memory Specification — E‑commerce Customer Support Agent

**Purpose:** Define concise, implementation-ready memory behavior and APIs using Python's LRU cache for short-term session memory, FAISS for semantic vector storage, and SQLite for persistent canonical facts and summaries.

## Overview
- Short-term (hot) memory: **LRU cache** (in-memory) for last N turns and active task state.
- Semantic (mid/long-term) memory: **FAISS** index for embeddings + metadata for retrieval by relevance.
- Persistent canonical store: **SQLite** for summaries, canonical facts, profiles, and audit pointers.

## Data model (minimal)
- Memory Entry (stored in SQLite and optionally in FAISS):
  - id (uuid), user_id, type (session|summary|fact|profile), text, metadata (json), created_at, updated_at, ttl_until, faiss_id
- FAISS vector metadata: id (int), memory_id (uuid), embedding_dim, created_at

## APIs (Memory node)
- `read_context(user_id, window=10)` → returns last `window` session entries + active task state.
- `search_memory(user_id, query, k=5, filters={})` → returns top-k semantically relevant mems (metadata + score).
- `write_context(user_id, entry: {text, type, metadata})` → stores entry in LRU + SQLite; if type in (summary,fact,profile) also index in FAISS.
- `summarize(user_id, before_ts, save=true)` → create condensed summary for older entries and store as `type=summary`.
- `clear_context(user_id)` → clears session LRU and optionally deletes session entries from SQLite.
- `delete_memory(memory_id)` → remove from all stores (honors forget requests).
- `compact(user_id)` → run summarization and pruning to stay within token budget.

## Retrieval pattern & budget control
1. Fetch last M session entries from LRU (e.g., M=6).
2. Run `search_memory` with user query or system prompt to get top K FAISS results (K=3).
3. Merge session items + FAISS results; sort by recency/relevance heuristic.
4. If tokens exceed budget (configurable, e.g., 2048 tokens), iteratively summarize oldest items until under budget.

## Summarization & condensation
- Use a compact summarization model (cheaper LLM) to condense older content into 1–3 line summaries with metadata (timestamp, related_order_ids).
- Replace older detailed entries with summary entries (move originals to audit logs table in SQLite) to avoid token bloat.

## PII & Privacy rules
- Redact or hash PII before storage (store last4 only for cards; hash emails and phone numbers).
- Gate destructive actions: do NOT allow use of memory-only evidence for authorization; require fresh verification.
- Implement `forget` endpoint that removes user's memories and purges FAISS vectors.

## Retention & TTL
- Session entries: TTL default 24 hours; LRU maxsize configurable (e.g., 500 entries).
- Summaries: keep for 90 days (configurable).
- Persistent facts/profiles: configurable retention, with an automatic compaction job.

## Consistency & concurrency
- Use per-user locks for writes (to LRU, SQLite, and FAISS updates) to avoid races.
- Batch FAISS adds in short bursts to improve performance and then flush to disk.

## Observability & metrics
- Track: cache hit rate, FAISS search latency, summarize frequency, tokens saved, compaction runs, forget requests handled.
- Expose Prometheus metrics and structured logs to the `logging` MCP node.

## Testing strategy
- Unit tests for read/write, search accuracy with seeded data, summarization correctness, and PII redaction.
- Integration tests using mock MCP servers and fixtures: simulate long conversations, token budget exceedance, and forget requests.
- Scenario tests: replay conversation → compact → verify summary present and token usage reduced.

## Config & environment variables
- `MEMORY_CACHE_SIZE` (e.g., 500)
- `MEMORY_SESSION_TTL_SECONDS` (e.g., 86400)
- `FAISS_INDEX_PATH` (file path)
- `SQLITE_DB_PATH` (file path)
- `EMBEDDING_MODEL` (e.g., `text-embedding-3-small`)
- `SUMMARY_MODEL` (cheaper LLM id)
- `MEMORY_TOKEN_BUDGET` (e.g., 2048)

## Implementation notes
- Use `cachetools.LRUCache` (object cache) or `functools.lru_cache` for function-level caching; prefer `cachetools` for explicit control.
- Use FAISS with on-disk persistence and a SQLite metadata table to map vectors ↔ memory entries.
- Summarization should be incremental and idempotent; include origin pointers to original entries in archived audit logs.

---

**Next step:** Implement `memory` MCP node with these APIs, unit tests, and a background compaction worker.  
*Version 0.1 — concise, implementation-ready spec.*