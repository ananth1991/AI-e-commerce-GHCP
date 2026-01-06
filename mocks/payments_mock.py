from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: dict = {}
    meta: dict = {}

REFUNDS = {}

@app.get("/health")
def health():
    return {"status": "ok", "uptime": 0}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    if req.action == "create_refund":
        order_id = req.args.get("order_id")
        amount = req.args.get("amount")
        if amount and amount > 10000:
            return {"status": "error", "error": {"code": "insufficient_funds", "msg": "Amount too large"}}
        refund_id = str(uuid.uuid4())
        REFUNDS[refund_id] = {"refund_id": refund_id, "order_id": order_id, "amount": amount}
        return {"status": "ok", "result": REFUNDS[refund_id], "trace": {"trace_id": refund_id}}
    if req.action == "get_payment_status":
        order_id = req.args.get("order_id")
        return {"status": "ok", "result": {"status": "captured", "order_id": order_id}}
    return {"status": "error", "error": {"code": "unknown_action"}}
