# Tool Mocking Strategy — High Priority Tools (MCP servers)

**Purpose:** Provide a concise, implementable strategy to mock the high-priority tools (Order Service, Product Search, Pricing/Calculator, Identity Verification, Payments/Refunds, FAQ, Validator, Escalation, Memory, Logging) inside lightweight MCP-wrapped mock servers for testing.

## Scope & Assumptions
- Mocks target the **High** priority tools listed in the integration matrix.
- Tests will run locally/CI using lightweight MCP servers that expose a simple request/response API the LangGraph nodes can call.
- Implementation tech: **FastAPI** (or Flask), in-memory store (dict/SQLite/Redis), and a minimal MCP wrapper where each mock is a node exposing an `invoke` method.
- Keep mocks deterministic and seedable; provide ways to simulate errors, latency, and edge cases.

## Design Principles ✅
- **Deterministic by default**: same seed → same behavior. Allow randomized scenarios via config flags.
- **Stateful when needed**: order lifecycle (placed → shipped → delivered), returns and refunds persist for the test session.
- **Configurable failure modes**: timeouts, 5xx, invalid responses, inconsistent data.
- **Simple contract**: JSON request/response, include `status`/`error` fields.
- **Traceable**: return structured metadata for `trace_id`, `timestamp` and log actions for auditability.
- **PII-safe**: never store real production PII; use hashed identifiers in test data.

## MCP Server Contract (common)
- Endpoint: `POST /invoke`
- Body: `{ "action": "<action_name>", "args": { ... }, "meta": { "test_scenario": "name", "seed": 123 } }`
- Response: `{ "status": "ok|error", "result": <object>, "trace": { ... } }`
- Health: `GET /health` → `{ "uptime": seconds, "status": "ok" }`

Note: If your MCP framework exposes RPC/GRPC methods instead of HTTP, keep the same payload contract.

## Tool-specific mock contracts (minimal schemas)
- Order Service
  - Actions: `order_status`, `get_order`, `create_return`, `cancel_order`.
  - Example `order_status` request: `{"action":"order_status","args":{"order_id":"O-1001"}}`
  - Success result: `{status: "ok", result: {order_id, status, items:[{sku,qty}], eta, total, currency, customer_id}}`
  - Failure modes: `404` (no order), `permission_denied`, delayed response.

- Product Search
  - Actions: `product_search` (query, filters)
  - Result: `{status:"ok", result:[{id,title,price,currency,in_stock,url,sku}]}`
  - Failure modes: empty results, inconsistent pricing

- Pricing / Calculator
  - Actions: `calculate`, `apply_discount`
  - Result: `{status:"ok", result:{value:number, currency, breakdown:[...]}}`
  - Failure modes: rounding errors, invalid discount code

- Identity Verification
  - Actions: `verify_identity` (method: otp/last4)
  - Result: `{status:"ok", result:{verified:true|false, method, notes}}`
  - Failure modes: intermittent verification failures, rate-limit

- Payments & Refunds
  - Actions: `create_refund`, `get_payment_status`
  - Result: `{status:"ok", result:{refund_id,status,amount,currency}}`
  - Failure modes: insufficient funds, API 5xx

- FAQ / Knowledge Base
  - Actions: `faq_lookup` (question)
  - Result: `{status:"ok", result:{answer,confidence,source_id}}`
  - Failure modes: low confidence, outdated info

- Validator / Sanity Checker
  - Actions: `validate` (tool_result, rule_set)
  - Result: `{status:"ok", result:{valid:true|false, issues:[...]}}`

- Escalation / Human Queue
  - Actions: `escalate` (payload)
  - Result: `{status:"ok", result:{ticket_id, status}}`

- Memory Store
  - Actions: `read_context`, `write_context`, `clear_context`
  - Result: `{status:"ok", result:{...}}`

- Logging & Observability
  - Actions: `log_trace`, `get_trace`
  - Result: `{status:"ok", result:{trace_id}}`

## State & Seeding
- Provide JSON fixtures (e.g., `fixtures/orders.json`, `fixtures/products.json`) to seed initial state at server startup.
- Support a `--seed` or `TEST_SCENARIO` env var to load predefined patterns (happy-path, missing data, flaky-payment, escalation-needed).
- Allow dynamic mutation during tests (e.g., creating returns should change order state).

## Failure & Latency Simulation
- Per-action flags to simulate: `delay_ms`, `http_error` (400/500), `invalid_response` (malformed schema), `partial_success`.
- Provide a central config API (e.g., `POST /configure` with JSON) to toggle scenarios at runtime.

## Test Harness & Control API
- Expose a `POST /simulate` endpoint to set scenarios for multiple servers (set seeds, failure modes, and latency) to make deterministic E2E tests.
- Add `GET /state` for introspecting in-memory state during debugging.

## Observability & Logs
- Structured logs (JSON) including `request_id`, `action`, `args`, `response_status`, `duration_ms`.
- Export metrics: calls per action, error rates, average latency (via Prometheus endpoint `/metrics`).

## Security & Privacy
- Never include production secrets or real personal data in fixtures.
- Use hashed IDs and fake emails/names in seed data.

## Running & CI
- Minimal `docker-compose` with one container per mock service; or run locally via `uvicorn mock_order:app --port 8001`.
- Provide a `make test-mocks` target that starts mocks and runs the test suite.

## Testing strategy
- Unit tests: individual mock action handlers (success/failure cases).
- Integration tests: LangGraph nodes against mock MCP servers (happy path, edge cases, failure modes).
- Scenario tests: run end-to-end flows (order lookup → create return → create refund) under multiple scenarios.

## Example quick-start (local)
1. Seed data: `fixtures/seed.json`
2. Start order mock: `TEST_SCENARIO=happy uvicorn mocks.order:app --port 8001`
3. Start other mocks similarly on different ports.
4. Point LangGraph test nodes to mock MCP endpoints and run integration tests.

---

**Next step:** I can scaffold lightweight mock MCP server stubs for the High-priority tools (with fixtures and CI scripts). Let me know if you want Python/FastAPI examples included.
