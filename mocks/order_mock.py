from fastapi import FastAPI
from pydantic import BaseModel
from ecommerce_agent_project.mock_data import ORDERS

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
    if req.action == "order_status":
        order_id = req.args.get("order_id")
        order = ORDERS.get(order_id)
        if order:
            return {"status": "ok", "result": order, "trace": {"trace_id": f"order-{order_id}"}}
        return {"status": "error", "error": {"code": "not_found", "msg": "Order not found"}, "trace": {"trace_id": f"order-{order_id}"}}
    return {"status": "error", "error": {"code": "unknown_action", "msg": "Action not implemented"}}
