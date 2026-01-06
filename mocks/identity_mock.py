from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: dict = {}
    meta: dict = {}

@app.get("/health")
def health():
    return {"status": "ok", "uptime": 0}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    if req.action == "verify_identity":
        user_id = req.args.get("user_id")
        method = req.args.get("method")
        # For tests: if user_id ends with '1' verify true, else false
        verified = str(user_id).endswith("1")
        return {"status": "ok", "result": {"verified": verified, "method": method}, "trace": {"trace_id": "id-1"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
