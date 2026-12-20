from fastapi.testclient import TestClient

from shopapi.main import app

client = TestClient(app)


def test_quote() -> None:
    r = client.get("/quote", params={"price": 1000, "percent": 10})
    assert r.status_code == 200
    assert r.json() == {"price": 1000, "total": 900}


def test_quote_refuses_a_negative_price() -> None:
    r = client.get("/quote", params={"price": -1})
    assert r.status_code == 422
    assert r.json() == {"detail": "negative price"}
