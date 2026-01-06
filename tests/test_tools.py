from ecommerce_agent_project.tools import order_status, product_search, calculate, faq_lookup


def test_order_status_found():
    res = order_status("O-1001")
    assert res["status"] == "ok"
    assert "result" in res and res["result"]["order_id"] == "O-1001"


def test_order_status_not_found():
    res = order_status("O-9999")
    assert res["status"] == "error"


def test_product_search():
    res = product_search("Blue")
    assert res["status"] == "ok"
    assert isinstance(res["result"], list)
    assert any("Blue" in p["title"] for p in res["result"]) if res["result"] else True


def test_calculate():
    items = [{"price": 10, "qty": 2}]
    res = calculate(items, shipping=5, tax_rate=0.1)
    assert res["status"] == "ok"
    assert res["result"]["currency"] == "USD"
    expected = round(10 * 2 + 10 * 2 * 0.1 + 5, 2)
    assert res["result"]["value"] == expected


def test_faq_lookup():
    res = faq_lookup("return policy")
    assert res["status"] == "ok"
    assert "answer" in res["result"]
