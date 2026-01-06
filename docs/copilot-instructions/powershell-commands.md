# GitHub Copilot — PowerShell Tips & Best Practices ⚡

- **Use cmdlets and absolute paths** (e.g., `Get-Content`, `Test-Path`). Prefer PowerShell cmdlets over Unix-like tools when available.
- **Chain commands with semicolons** (`;`) — do not use `&&` in PowerShell scripts.
- **Paths**: quote paths with spaces: `"C:\Path With Spaces\script.ps1"`.
- **Environment variables**: set in a session using `$env:VAR = 'value'` or for one-off commands: `cmd /c "set VAR=value && python script.py"`.
- **Virtual env activation** (Windows): `.\.\venv\Scripts\Activate` then `python -m pip install -r requirements.txt`.
- **Running background tasks**: use `Start-Process` or `Start-Job` for background jobs.
- **Use Test-Path** before acting on files: `if (Test-Path $path) { ... }`.
- **Output formatting**: prefer `ConvertTo-Json` to return structured output from scripts for machine consumption.
- **Error handling**: set `$ErrorActionPreference = 'Stop'` in scripts and use `try { } catch { }`.
- **Example (start mock server)**:
  - `cd .\mocks; uvicorn mock_order:app --port 8001`  # Use PowerShell terminal; prefer absolute paths

> Tip: Keep PowerShell scripts idempotent and use descriptive logging for easy debugging.