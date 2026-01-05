"""Tool function stubs used by the agent and tests.
These are simple wrappers around the mock data for local dev.
"""
from typing import List, Dict, Any, Optional
from .mock_data import ORDERS, PRODUCTS, FAQ


def order_status(order_id: str) -> Dict[str, Any]:
    order = ORDERS.get(order_id)
    if not order:
        return {"status": "error", "error": {"code": "not_found", "msg": "Order not found"}}
    return {"status": "ok", "result": order}


def product_search(query: str, k: int = 10) -> Dict[str, Any]:
    # very simple substring search for demo purposes
    results = [p for p in PRODUCTS.values() if query.lower() in p["title"].lower()]
    return {"status": "ok", "result": results[:k]}


def calculate(items: List[Dict[str, Any]], shipping: float = 0.0, tax_rate: float = 0.0) -> Dict[str, Any]:
    subtotal = sum(i.get("price", 0) * i.get("qty", 1) for i in items)
    tax = subtotal * tax_rate
    total = round(subtotal + tax + shipping, 2)
    breakdown = [{"subtotal": subtotal, "tax": round(tax, 2), "shipping": shipping, "total": total}]
    return {"status": "ok", "result": {"value": total, "currency": "USD", "breakdown": breakdown}}


def faq_lookup(question: str) -> Dict[str, Any]:
    # naive match
    for entry in FAQ:
        if question.lower() in entry["question"].lower():
            return {"status": "ok", "result": {"answer": entry["answer"], "confidence": entry["confidence"]}}
    return {"status": "ok", "result": {"answer": "Sorry, I don't know.", "confidence": 0.0}}
