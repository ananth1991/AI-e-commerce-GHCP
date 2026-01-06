from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: dict = {}
    meta: dict = {}

TRACES = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    if req.action == "log_trace":
        trace = req.args.get("trace_obj", {})
        trace_id = str(uuid.uuid4())
        TRACES[trace_id] = trace
        return {"status": "ok", "result": {"trace_id": trace_id}}
    if req.action == "get_trace":
        tid = req.args.get("trace_id")
        t = TRACES.get(tid)
        if t:
            return {"status": "ok", "result": t}
        return {"status": "error", "error": {"code": "not_found"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
