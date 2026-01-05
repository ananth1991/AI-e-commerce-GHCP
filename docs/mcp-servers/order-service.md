# MCP Spec — Order Service

Purpose: Lookup and manage orders (status, cancel, returns) for tests.

Endpoints (HTTP MCP contract):
- POST /invoke { action, args, meta }
- GET /health
- POST /configure { scenario, seed, failure_modes }
- GET /state

Actions:
- order_status({order_id}) -> {status, order_id, items, eta, total, currency, customer_id}
- get_order({order_id}) -> {order_object}
- create_return({order_id, items, reason}) -> {return_id, status}
- cancel_order({order_id}) -> {cancel_id, status}

Behavior & State:
- Stateful: order lifecycle persisted in-memory for session.
- Seed with fixtures/orders.json; support scenarios: happy, missing-order, permission-denied, flaky.

Failure modes / simulation:
- Delay: delay_ms
- Errors: 404, permission_denied, 500
- Inconsistent data toggle

Trace & Response contract:
- Always return: {status: "ok"|"error", result: {...}|null, error?: {...}, trace: {trace_id, duration_ms}}

Port suggestion: 8001
Notes: Use hashed customer IDs in fixtures; support changing order state via POST /configure or specific actions.