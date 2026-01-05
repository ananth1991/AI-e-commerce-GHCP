# MCP Spec — Product Search

Purpose: Return product results and metadata for search queries.

Endpoints:
- POST /invoke
- GET /health
- POST /configure {scenario, seed}
- GET /state

Actions:
- product_search({query, filters, k=10}) -> [{id, title, price, currency, in_stock, sku, url, image}]
- get_product({id}) -> {id, title, price, currency, in_stock, description}

Behavior:
- Deterministic by default; seedable fixtures/products.json.
- Support empty-result and inconsistent-pricing scenarios.

Failure modes:
- empty results, malformed item, latency
- provide flags for `invalid_schema` and `partial_success`

Response format:
- {status: "ok"|"error", result: [...], trace: {...}}

Port suggestion: 8002
Notes: Include category/tags in fixtures for filter testing.