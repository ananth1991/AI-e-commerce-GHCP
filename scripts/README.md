Scripts for running services and mock MCP servers (PowerShell)

Usage examples:
- Start a single mock:
  .\start_order_mock.ps1

- Start all mocks in background:
  .\start_all_mocks.ps1

- Start Streamlit UI:
  .\start_streamlit.ps1

- Start full dev environment (mocks + streamlit):
  .\start_dev_env.ps1

Notes:
- Ensure the project's venv is activated or that `python`/`uvicorn`/`streamlit` are on PATH.
- Scripts use `Start-Process` to run services in background windows for convenience on Windows.
- The mocks are FastAPI apps under `ecommerce_agent_project/mocks/*.py` and expose `/invoke` and `/health` endpoints.