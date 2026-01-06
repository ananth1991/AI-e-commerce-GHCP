# GitHub Copilot — LangGraph Best Practices 🔧

- **Pattern clarity**: prefer a single agent planning pattern per implementation (e.g., **ReAct** for tool-heavy flows). Document the pattern in `docs/` and keep prompt templates consistent.
- **Tool schema-first design**: define minimal JSON schemas for each tool (inputs/outputs). Use TypedDict or pydantic models to enforce contracts.
- **Emit structured Actions** from the LLM (JSON or function-like `Action: tool_name(json_args)`) and validate before calling tools.
- **Validator node**: always canonicalize and validate tool outputs before irreversible actions.
- **Limit per-turn planning**: cap action/observation steps per turn (e.g., 3–6) and ask clarifying questions for ambiguity.
- **Replayable traces**: log Thought/Action/Observation/Final Answer with `request_id` for debugging and tests.
- **Testing with MCP mocks**: drive tests using seedable MCP mock servers and deterministic seeds for reproducible scenarios.
- **Memory usage**: design memory reads (session + semantic) and budget control to prevent token bloat.
- **Security**: avoid placing raw PII into prompts; use hashed IDs and require identity verification for sensitive ops.
- **Fail-safe & escalation**: implement auto-escalation rules after retries or on high-risk actions.

> Keep prompts minimal and explicit. Use Copilot to help write prompt templates and test harnesses, but verify generated prompts manually.