from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: Dict[str, Any] = {}
    meta: Dict[str, Any] = {}

@app.get("/health")
def health():
    return {"status": "ok", "uptime": 0}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    # Very small, deterministic diagnostics generator for tests
    if req.action == "diagnostics":
        code = req.args.get("code", "")
        diagnostics = []
        # simple heuristic rules for deterministic diagnostics
        if "TODO" in code:
            diagnostics.append({"severity": "warning", "message": "TODO left in code", "line": 1, "col": 1})
        if "= \"" in code or "= '" in code:
            # naive type mismatch hint (string assigned to int annotated var)
            diagnostics.append({"severity": "error", "message": "Possible type mismatch: assigned string to numeric", "line": 1, "col": 1})
        if "def " in code and "pass" not in code and ":" not in code:
            diagnostics.append({"severity": "error", "message": "Syntax error: missing ':' in function def", "line": 1, "col": 1})
        return {"status": "ok", "result": {"diagnostics": diagnostics}, "trace": {"trace_id": "pylance-test"}}
    return {"status": "error", "error": {"code": "unknown_action", "msg": "Action not implemented"}}
