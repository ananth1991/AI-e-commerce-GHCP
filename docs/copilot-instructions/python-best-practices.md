# GitHub Copilot — Python Best Practices ✅

- **Use type hints everywhere** (function args, returns, dataclasses) to help Copilot suggest precise code and to improve Pylance diagnostics.
- **Follow a consistent formatter**: use **Black** (auto-format on save) and **isort** for imports.
- **Lint and static-check**: run **flake8**/**ruff** and enable Pylance strict type checking in VS Code.
- **Write small, testable functions** (single responsibility). Aim for <80 lines where reasonable.
- **Prefer dataclasses / TypedDicts** for structured data (tool schemas, requests/responses).
- **Use explicit error handling** (raise custom exceptions for domain errors). Avoid broad `except:` blocks.
- **Secrets & config**: store secrets in `.env` and load via `python-dotenv`; never hardcode keys.
- **Testing**: use **pytest** with fixture patterns and deterministic seeds. Mock external services in unit tests.
- **CI**: add tests and linting to CI; fail CI on style or type errors.
- **Docstrings & examples**: add concise docstrings and short usage examples for public functions.
- **Logging**: prefer `logging` over `print`; include structured context (request_id, user_id) for traces.
- **Idempotency & retries**: add idempotency keys for external side‑effects and retry with exponential backoff.

> Tip: Keep functions small and typed so Copilot produces safer, testable suggestions.