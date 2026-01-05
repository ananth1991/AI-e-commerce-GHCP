# MCP Spec — FAQ / Knowledge Base

Purpose: Provide canned answers to policy and common questions.

Endpoints: POST /invoke, GET /health, POST /configure, GET /state

Actions:
- faq_lookup({question}) -> {answer, confidence, source_id}
- refresh_index() -> {status}

Behavior:
- Seed from fixtures/faqs.json; support semantic + keyword lookup.
- Return confidence score and source id for displaying citations.

Failure modes:
- low_confidence (fallback), outdated_info flag

Response contract:
- {status:"ok"|"error", result:{answer,confidence,source_id}, trace:{...}}

Port suggestion: 8006
Notes: Include test scenarios for conflicting answers and low confidence.