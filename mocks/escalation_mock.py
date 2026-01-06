from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: dict = {}
    meta: dict = {}

TICKETS = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    if req.action == "escalate":
        ticket_id = str(uuid.uuid4())
        payload = req.args.get("payload", {})
        TICKETS[ticket_id] = {"ticket_id": ticket_id, "payload": payload}
        return {"status": "ok", "result": {"ticket_id": ticket_id, "status": "queued"}}
    if req.action == "get_ticket":
        tid = req.args.get("ticket_id")
        t = TICKETS.get(tid)
        if t:
            return {"status": "ok", "result": t}
        return {"status": "error", "error": {"code": "not_found"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
