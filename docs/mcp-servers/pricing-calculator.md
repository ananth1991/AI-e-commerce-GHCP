# MCP Spec — Pricing / Calculator

Purpose: Compute totals, apply discounts and return detailed breakdowns.

Endpoints: POST /invoke, GET /health, POST /configure, GET /state

Actions:
- calculate({items:[{price,currency,qty}], shipping, tax_rate}) -> {value, currency, breakdown}
- apply_discount({price, discount_code}) -> {final_price, discount_applied, breakdown}

Behavior:
- Deterministic; supports rounding modes and currency rules.
- Seedable discount codes in fixtures/discounts.json.

Failure modes:
- invalid_discount, rounding_error, timeout

Response contract:
- {status: "ok"|"error", result: {...}, trace: {...}}

Port suggestion: 8003
Notes: expose `rules` endpoint for tests to inject tax and rounding rules.