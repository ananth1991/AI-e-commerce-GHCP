from fastapi import FastAPI
from pydantic import BaseModel
from collections import defaultdict
import time

app = FastAPI()

class InvokeRequest(BaseModel):
    action: str
    args: dict = {}
    meta: dict = {}

STORE = defaultdict(list)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/invoke")
async def invoke(req: InvokeRequest):
    if req.action == "read_context":
        user_id = req.args.get("user_id")
        window = req.args.get("window", 10)
        seq = STORE.get(user_id, [])[-window:]
        return {"status": "ok", "result": {"context": seq}}
    if req.action == "write_context":
        user_id = req.args.get("user_id")
        entry = req.args.get("entry")
        entry["ts"] = time.time()
        STORE[user_id].append(entry)
        return {"status": "ok", "result": {"status": "written"}}
    if req.action == "clear_context":
        user_id = req.args.get("user_id")
        STORE[user_id] = []
        return {"status": "ok", "result": {"status": "cleared"}}
    return {"status": "error", "error": {"code": "unknown_action"}}
