"""Simple, lightweight ReAct-style agent for local development.
This implements a tiny heuristic ReAct loop for demos/tests: simple intent routing
(order id check, product search, FAQ) and emits a trace of Thought/Action/Observation.
"""
from typing import Dict, Any, List
import re

from .tools import order_status, product_search, faq_lookup


class ReActAgent:
    def __init__(self, llm_client=None):
        self.llm = llm_client

    def _append_trace(self, trace: List[Dict[str, Any]], ttype: str, text: str, detail: Dict[str, Any] = None):
        trace.append({"type": ttype, "text": text, "detail": detail or {}})

    def handle_message(self, user_id: str, message: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Handle a user message with a small heuristic ReAct implementation.

        Returns:
            {"reply": str, "trace": [{type, text, detail}, ...]}
        """
        trace: List[Dict[str, Any]] = []
        msg = (message or "").strip()

        # Simple order id detection
        order_match = re.search(r"\bO-\d+\b", msg, re.IGNORECASE)
        if order_match:
            order_id = order_match.group(0)
            self._append_trace(trace, "Thought", f"Check order status for {order_id}")
            self._append_trace(trace, "Action", f"order_status(order_id={order_id})")
            obs = order_status(order_id)
            self._append_trace(trace, "Observation", str(obs.get("result") or obs.get("error")))

            if obs.get("status") == "ok":
                r = obs["result"]
                eta = r.get("eta") or "unknown"
                reply = f"Order {order_id} is {r.get('status')}. ETA: {eta}."
                self._append_trace(trace, "Final Answer", reply)
                return {"reply": reply, "trace": trace}
            else:
                reply = "I couldn't find that order. Can you confirm the order id?"
                self._append_trace(trace, "Final Answer", reply)
                return {"reply": reply, "trace": trace}

        # Product search heuristic
        if any(k in msg.lower() for k in ("find", "search", "looking for", "show me")):
            q = msg
            self._append_trace(trace, "Thought", f"Search products for '{q}'")
            self._append_trace(trace, "Action", f"product_search(query={q})")
            obs = product_search(q)
            self._append_trace(trace, "Observation", f"{len(obs.get('result', []))} results")
            items = obs.get("result", [])
            if items:
                top = items[0]
                reply = f"Found {top.get('title')} priced at {top.get('price')} {top.get('currency')}"
                self._append_trace(trace, "Final Answer", reply)
                return {"reply": reply, "trace": trace}
            else:
                reply = "No products matched your query. Want me to broaden the search?"
                self._append_trace(trace, "Final Answer", reply)
                return {"reply": reply, "trace": trace}

        # FAQ fallback
        if any(k in msg.lower() for k in ("return policy", "return", "shipping", "how long")):
            self._append_trace(trace, "Thought", "Lookup FAQ for policy question")
            self._append_trace(trace, "Action", f"faq_lookup(question={msg})")
            obs = faq_lookup(msg)
            ans = obs.get("result", {}).get("answer", "Sorry, I don't have an answer for that.")
            self._append_trace(trace, "Observation", ans)
            self._append_trace(trace, "Final Answer", ans)
            return {"reply": ans, "trace": trace}

        # Default fallback
        self._append_trace(trace, "Thought", "Clarify user intent")
        reply = "I can help with orders, product search, pricing, and returns. What would you like to do?"
        self._append_trace(trace, "Final Answer", reply)
        return {"reply": reply, "trace": trace}


if __name__ == "__main__":
    agent = ReActAgent()
    print(agent.handle_message("U-1", "Where's my order O-1001?"))
