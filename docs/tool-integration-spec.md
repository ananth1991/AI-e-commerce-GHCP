# Tool Integration Specification — High Priority Tools (ReAct + LangGraph)

**Purpose:** Concise implementation-facing spec describing how the LangGraph agent integrates with the High‑priority MCP-wrapped tool mocks (Order, Product, Pricing,  FAQ,  Memory).

## Common contract (all MCP mocks)
- Endpoint: POST /invoke
  - Body: { action: "<action>", args: { ... }, meta: { request_id, test_scenario?, seed? } }
  - Response: { status: "ok" | "error", result: <object> | null, error?: {code,msg}, trace: {trace_id,duration_ms} }
- Health: GET /health -> { status: "ok", uptime }
- Configure: POST /configure -> set scenario, delays, failures
- State: GET /state -> inspect in-memory state (for test assertions)
- Prometheus metrics: /metrics (where provided)

Defaults & policies
- Timeout: 3000ms per call (use operation-specific override). Retry on transient errors (5xx, timeout) with at most 2 retries and exponential backoff (200ms -> 500ms). Do NOT retry on 4xx unless idempotent.
- Idempotency: actions like `create_refund` must accept or return an `idempotency_key` to prevent duplicate side‑effects in retries.
- Authentication: in test env, use a test API key header `X-MCP-TEST-KEY` (optional); production clients must use secure auth.
- Tracing: include `request_id` in meta; all responses must return `trace.trace_id`.

## Tool-specific integration notes (summary)

- Order Service (port 8001)
  - Node: `order_service`
  - Key actions: `order_status`, `get_order`, `create_return`, `cancel_order`
  - Important: require identity verification token for destructive actions; validate `order_id` format; check `status` in response before proceeding.

- Product Search (port 8002)
  - Node: `product_search`
  - Key actions: `product_search`, `get_product`
  - Important: return `in_stock` and `price` normalized; support pagination and filter args.

- Pricing / Calculator (port 8003)
  - Node: `pricing`
  - Key actions: `calculate`, `apply_discount`
  - Important: return `breakdown[]` with line-level info; expose currency and rounding rules.

- FAQ / Knowledge Base (port 8006)
  - Node: `faq`
  - Key actions: `faq_lookup`, `refresh_index`
  - Important: return confidence; LangGraph must fallback to web_search when confidence < 0.5.

- Memory Store (port 8009)
  - Node: `memory`
  - Key actions: `read_context`, `write_context`, `clear_context`
  - Important: redact PII before write; support TTL and windowed reads.

## Error handling & validation flow (LangGraph integration)
- Validate all tool outputs via the `validator` node before using outputs in LLM decisions for irreversible actions.
- For actions with side effects: require explicit `confirm` signal from the user or an `idempotency_key` and a `verified` identity token.
- On repeated failures (2 retries failed), escalate automatically with `escalation` node, including the ReAct trace.

## Testing & Simulation hooks
- All mocks expose `/configure` to set scenario (happy, flaky-payment, permission-denied, low-confidence, slow-latency).
- Use deterministic seeds for fixture-based scenarios; test harness should set `meta.seed` and `meta.test_scenario` per test.
- Include integration tests for common flows:
  - product_search → add-to-cart price calc → apply_discount
  - identity flow (OTP) gating refund
  - validator rejecting invalid refund amount

## Client implementation checklist for each LangGraph node
- Implement HTTP client with: timeout, retry, backoff, idempotency header support, and trace propagation.
- Map actions to MCP `action` strings with JSON-serializable args.
- Implement graceful degradation and fallbacks (e.g., FAQ low-confidence → web_search).
- Add unit tests mocking MCP responses and integration tests against running mock servers.

---

**Next step:** Implement LangGraph client stubs for nodes listed above and add integration tests using the configured mock MCP servers.

*Version 0.1 — concise integration spec*