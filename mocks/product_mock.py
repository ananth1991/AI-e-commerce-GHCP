from fastapi import FastAPI
from pydantic import BaseModel
from ecommerce_agent_project.mock_data import PRODUCTS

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
    if req.action == "product_search":
        query = req.args.get("query", "")
        results = [p for p in PRODUCTS.values() if query.lower() in p["title"].lower()]
        return {"status": "ok", "result": results, "trace": {"trace_id": f"search-{query}"}}
    if req.action == "get_product":
        pid = req.args.get("id")
        p = PRODUCTS.get(pid)
        if p:
            return {"status": "ok", "result": p}
        return {"status": "error", "error": {"code": "not_found"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
