# Agent Planner Specification — ReAct (LangGraph)

**Purpose:** Define a concise, implementable planner for the E‑commerce Customer Support Agent using the **ReAct** pattern implemented with **LangGraph** and an LLM for reasoning.

## Goals ✅
- Resolve common customer intents (order status, product lookup, discounts, refunds) accurately and with minimal tool calls.
- Maintain safe handling of PII and provide clear escalation points for risky operations.
- Produce auditable reasoning traces (Thoughts/Actions/Observations).

## Architecture (high level) 🔧
- LangGraph orchestrates nodes: **LLM (ReAct)**, **Tool Nodes** (Order API, Product Search, Calculator, Web Search, FAQ DB), **Memory Store**, **Validator**, **Escalation/Human Queue**, **UI**.
- The LLM acts as planner + executor using ReAct: interleaved internal reasoning (`Thought:`) and explicit tool `Action:` calls.

## ReAct Interaction Loop 🎯
1. **Input**: user message + relevant memory/context.
2. **Thought**: LLM reasons about intent and next action(s).
3. **Action**: LLM emits `Action: <tool_name>(json_args)` to call a tool node.
4. **Observation**: tool returns structured data; LLM receives as `Observation:` and continues reasoning.
5. **Termination**: when LLM emits `Final Answer:` or a terminal action (e.g., `EscalateToHuman`).

Use a 3–6 step limit per turn before asking for clarification or summarizing partial progress.

## Tools & Schemas 🧰
- `order_status(order_id: str) -> {status, items, estimated_delivery, customer_confirmed_id?}`
- `product_search(query: str, filters?: object) -> [{id, title, price, in_stock, url}]`
- `calculator(expression: str) -> {value: number, currency: str}`
- `web_search(query: str, k: int=3) -> [{title, snippet, url}]`
- `faq_lookup(question: str) -> {answer, confidence}`

Tool outputs must be JSON-serializable and include a `status` or `error` field for robust handling.

## Planning & Decision Rules 🧭
- **Intent routing**: quick NL classifier to pick (Order, Product, Pricing, FAQ, Other). If low confidence (<0.6), ask a clarifying question.
- **Tool selection**: prefer direct tools (order/product/calculator/faq) before web search.
- **Multi-step flows**: create a small plan (2–5 steps), execute sequentially, validate outputs, and confirm with user before irreversible actions.
- **Backtracking**: if an action fails or returns inconsistent data, LLM should try an alternative (max 2 retries), then escalate.
- **Rate limiting**: avoid repeated identical tool calls; cache recent results for 30s.

## Validation & Confirmation ✅
- Validate identifying info before sensitive actions (last 4 of card, order id + confirmation question).
- Present a **summary confirmation** before refunds/cancellations (show amount, reason, next steps) and require a user explicit confirmation.

## Human-in-loop & Escalation ⚠️
- Escalate when:
  - Refund or action > `ESCALATION_THRESHOLD` (configurable)
  - Repeated tool failures or contradictory data
  - User requests supervisor/human
- Escalation payload: `user_id`, `summary`, `trace: [Thoughts/Actions/Observations]`, `priority`.

## Memory & Privacy 🔒
- Store short-term dialogue context (last N turns) and user preferences; persist minimal PII (hashed identifiers) and redact tokens in logs.
- Retention policy and access control must be defined in deployment.

## Observability & Logging 📋
- Log all agent traces: `request_id`, `timestamp`, `Thought`, `Action`, `Observation`, `Final Answer`.
- Track metrics: intent accuracy, tool success rate, mean time to resolution (MTTR), escalation rate.

## Prompt Template (compact) ✍️
```
You are a helpful ecommerce assistant. Use available tools to answer user requests. Follow ReAct format exactly.
Thought: <reasoning about next step>
Action: <tool_name>(<json_args>)
Observation: <tool output>
... (repeat)
Final Answer: <user-facing answer>
```

Include instruction to ask for clarifying questions when critical info is missing.

## Testing & QA ✅
- Unit test each tool client with mocked API responses.
- Integration tests for end-to-end flows (order lookup, return, refund) using synthetic data.
- Regression tests for escalation and privacy behavior.

## LangGraph Node Mapping 📌
- `llm_react` node: receives user+context, produces actions (tool calls) and final answers.
- `tool_*` nodes: `order`, `product`, `calculator`, `web`, `faq`.
- `validator` node: canonicalizes and checks tool outputs.
- `escalation` node: packages and pushes to human queue.
- `memory` node: read/write context.

## Example (short) 🧾
User: "Where's my order 12345?"
Thought: Check order status and verify customer access.
Action: order_status({"order_id": "12345"})
Observation: {status: "shipped", eta: "2026-01-08", items: [...]}
Final Answer: "Your order #12345 shipped and will arrive by 2026-01-08. Anything else I can help with?"

## Deployment & Env 🚀
- Required env vars: `OPENAI_API_KEY`, `LANGGRAPH_CONFIG`, `STREAMLIT_PORT`.
- Monitor billing for LLM usage and add fallbacks for API outages.

---

**Next step:** Implement `llm_react` node and tool stubs in LangGraph and create tests for the core flows.

*Version 0.1* — concise spec for implementation.
