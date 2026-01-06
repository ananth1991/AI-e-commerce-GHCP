from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: dict = {}
    meta: dict = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    if req.action == "validate":
        tool_result = req.args.get("tool_result", {})
        # simple rule: refunds should not exceed 1000 in tests
        issues = []
        if tool_result.get("amount") and tool_result.get("amount") > 1000:
            issues.append({"code": "refund_too_large", "message": "Refund exceeds threshold"})
        return {"status": "ok", "result": {"valid": len(issues) == 0, "issues": issues}}
    return {"status": "error", "error": {"code": "unknown_action"}}
