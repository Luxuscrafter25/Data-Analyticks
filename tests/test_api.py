def test_health(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_create_and_list_sale(client):
    payload = {"order_date":"2026-05-10","product":"Test Laptop","region":"North",
               "quantity":2,"unit_price":500,"category":"Computers"}
    response = client.post("/api/v1/sales", json=payload)
    assert response.status_code == 201
    assert response.json["data"]["revenue"] == 1000.0
    listing = client.get("/api/v1/sales")
    assert listing.status_code == 200
    assert listing.json["pagination"]["total"] == 1

def test_validation_rejects_bad_quantity(client):
    payload = {"order_date":"2026-05-10","product":"Test","region":"North",
               "quantity":0,"unit_price":10}
    assert client.post("/api/v1/sales", json=payload).status_code == 400
