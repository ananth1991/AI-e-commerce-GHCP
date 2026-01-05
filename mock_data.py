"""Lightweight mock datasets for local development and tests."""

ORDERS = {
    "O-1001": {
        "order_id": "O-1001",
        "status": "shipped",
        "items": [{"sku": "P-001", "qty": 1}],
        "eta": "2026-01-08",
        "total": 49.99,
        "currency": "USD",
        "customer_id": "U-1"
    },
    "O-1002": {
        "order_id": "O-1002",
        "status": "processing",
        "items": [{"sku": "P-002", "qty": 2}],
        "eta": None,
        "total": 129.98,
        "currency": "USD",
        "customer_id": "U-2"
    }
}

PRODUCTS = {
    "P-001": {"id": "P-001", "title": "Blue T-Shirt", "price": 49.99, "currency": "USD", "in_stock": True, "sku": "P-001", "url": "https://store.example/p/001"},
    "P-002": {"id": "P-002", "title": "Red Hat", "price": 64.99, "currency": "USD", "in_stock": True, "sku": "P-002", "url": "https://store.example/p/002"}
}

FAQ = [
    {"id": "F-1", "question": "What is the return policy?", "answer": "You can return items within 30 days with receipt.", "confidence": 0.98},
    {"id": "F-2", "question": "How long does shipping take?", "answer": "Shipping typically takes 3-5 business days.", "confidence": 0.95}
]
