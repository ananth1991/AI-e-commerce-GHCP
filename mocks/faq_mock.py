from fastapi import FastAPI
from pydantic import BaseModel
from ecommerce_agent_project.tools import faq_lookup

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
    if req.action == "faq_lookup":
        question = req.args.get("question", "")
        res = faq_lookup(question)
        return {"status": res.get("status"), "result": res.get("result"), "trace": {"trace_id": "faq-1"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
