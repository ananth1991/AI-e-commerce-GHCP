# GitHub Copilot — Pylance & MCP Test Tips 🧪

- **Pylance configuration** (VS Code): set `python.analysis.typeCheckingMode` to `basic` or `strict` in `settings.json` for stronger type checks.
- **Extra paths**: add `python.analysis.extraPaths` if using local packages or `src` layout so Pylance resolves imports.
- **Testing workflow**:
  - Use `pytest` with `pytest.ini` or `pyproject.toml` configured for discovery.
  - Use deterministic seeds and inject `meta.seed` into MCP `/invoke` payloads for reproducible tests.
- **Running MCP tests**:
  - Start MCP FastAPI mocks in a terminal (example: `uvicorn mocks.order:app --port 8001`).
  - Run tests pointing to mock endpoints using environment variables (e.g., `MCP_ORDER_URL=http://localhost:8001 pytest tests/test_order_flow.py`).
- **Pylance + tests**: fix type issues flagged by Pylance before running tests — this reduces runtime errors and improves coverage.
- **Test isolation**: use fixtures to start/stop mocks and clean state between tests (`pytest` fixtures with `scope=function`).
- **Use `httpx` or `requests` with timeouts** in tests to avoid hanging when mocks are down.

> Tip: Combine Pylance static checks with `pytest` runs in CI to catch both typing and behavioral regressions early.