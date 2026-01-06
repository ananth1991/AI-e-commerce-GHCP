import subprocess
import sys
import time
import os
import signal
import httpx
import pytest

from ecommerce_agent_project.tools import pylance_check_code

PYLANCE_PORT = int(os.environ.get("PYLANCE_PORT", "8011"))
PYLANCE_URL = f"http://127.0.0.1:{PYLANCE_PORT}"


@pytest.fixture(scope="module")
def pylance_server():
    # start uvicorn for the pylance mock
    cmd = [sys.executable, "-m", "uvicorn", "ecommerce_agent_project.mocks.pylance_mock:app", "--port", str(PYLANCE_PORT), "--host", "127.0.0.1", "--log-level", "warning"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # wait for health
    for _ in range(20):
        try:
            r = httpx.get(PYLANCE_URL + "/health", timeout=1.0)
            if r.status_code == 200:
                break
        except Exception:
            time.sleep(0.2)
    else:
        proc.kill()
        raise RuntimeError("Pylance mock failed to start")

    yield

    # teardown
    proc.terminate()
    try:
        proc.wait(timeout=2)
    except subprocess.TimeoutExpired:
        proc.kill()


def test_pylance_type_mismatch(pylance_server):
    code = "x: int = 'hello'\n"
    res = pylance_check_code(code, PYLANCE_URL)
    assert res.get("status") == "ok"
    diags = res.get("result", {}).get("diagnostics", [])
    assert any(d.get("severity") == "error" for d in diags)
    assert any("type mismatch" in d.get("message", "").lower() for d in diags)


def test_pylance_todo_warning(pylance_server):
    code = "# TODO: refactor later\n"
    res = pylance_check_code(code, PYLANCE_URL)
    assert res.get("status") == "ok"
    diags = res.get("result", {}).get("diagnostics", [])
    assert any(d.get("severity") == "warning" for d in diags)
