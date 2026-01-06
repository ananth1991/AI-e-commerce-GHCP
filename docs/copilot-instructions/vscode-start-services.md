# GitHub Copilot — VS Code: Starting Services & Workflows ▶️

- **Extensions to install**: Python, Pylance, REST Client, Test Explorer (pytest), LangGraph / LangChain helpers if available.
- **Select interpreter**: `Ctrl+Shift+P` → `Python: Select Interpreter` → pick the venv (`./venv`).
- **Tasks**: create `/.vscode/tasks.json` tasks to start services:
  - `Start Order Mock` → `uvicorn mocks.order:app --port 8001`
  - `Start Streamlit` → `streamlit run app.py`
  - `Run Tests` → `pytest -q`
- **Debug / Launch**: add `/.vscode/launch.json` entries to run Python modules or attach to uvicorn/Streamlit for breakpoints.
- **Run in integrated terminal**: prefer the built-in terminal so environment variables and venv are available.
- **Environment files**: use `.env` and reference it in `settings.json` (`python.envFile`) to load keys into the run environment.
- **Use the Test Explorer** to run and debug tests, and add test markers in code (`@pytest.mark.*`).
- **Service orchestration**: for local development, use tasks with `isBackground=true` for long-running servers and `problemMatcher` if desired.

> Best practice: create one `Run Task` per mock/service and a composite task `Start Dev Environment` that launches all required services for local dev.