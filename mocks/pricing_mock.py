from fastapi import FastAPI
from pydantic import BaseModel
from ecommerce_agent_project.tools import calculate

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
    if req.action == "calculate":
        items = req.args.get("items", [])
        shipping = req.args.get("shipping", 0.0)
        tax_rate = req.args.get("tax_rate", 0.0)
        res = calculate(items, shipping=shipping, tax_rate=tax_rate)
        return {"status": res.get("status"), "result": res.get("result"), "trace": {"trace_id": "pricing-1"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
