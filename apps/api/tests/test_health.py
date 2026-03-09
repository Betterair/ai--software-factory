def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_version(client):
    response = client.get("/api/version")
    assert response.status_code == 200
    assert response.json()["version"] == "0.1.0"
