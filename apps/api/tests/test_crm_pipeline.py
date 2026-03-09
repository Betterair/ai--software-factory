from app.db.session import SessionLocal
from app.domains.pipeline.seed import seed_pipeline_stages


def test_customer_create(client):
    payload = {
        "name": "John Doe",
        "email": "john@doe.com",
        "phone": "3035551111",
        "address": "Denver, CO",
        "source": "website",
        "notes": "Interested in heat pump",
    }
    response = client.post("/api/customers", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "John Doe"


def test_lead_create(client):
    customer = client.post(
        "/api/customers",
        json={"name": "Jane Customer", "email": "jane@example.com", "phone": "3035552222"},
    ).json()

    lead_response = client.post(
        "/api/leads",
        json={
            "customer_id": customer["id"],
            "title": "Furnace replacement",
            "description": "Old furnace failing",
            "status": "new",
            "source": "phone",
            "estimated_value": 12500,
        },
    )
    assert lead_response.status_code == 201
    assert lead_response.json()["title"] == "Furnace replacement"


def test_stage_listing_and_board(client):
    db = SessionLocal()
    try:
        seed_pipeline_stages(db)
    finally:
        db.close()

    stages = client.get("/api/pipeline/stages")
    assert stages.status_code == 200
    assert len(stages.json()) == 7

    board = client.get("/api/pipeline/board")
    assert board.status_code == 200
    assert len(board.json()) == 7


def test_pipeline_move(client):
    db = SessionLocal()
    try:
        seed_pipeline_stages(db)
    finally:
        db.close()

    customer = client.post(
        "/api/customers",
        json={"name": "Alex Homeowner", "email": "alex@example.com", "phone": "3035553333"},
    ).json()

    lead = client.post(
        "/api/leads",
        json={
            "customer_id": customer["id"],
            "title": "AC replacement",
            "description": "Need estimate",
            "status": "new",
            "source": "facebook",
        },
    ).json()

    stages = client.get("/api/pipeline/stages").json()
    contacted = next(s for s in stages if s["name"] == "Contacted")

    move = client.post(
        "/api/pipeline/move",
        json={"lead_id": lead["id"], "to_stage_id": contacted["id"], "notes": "Reached customer"},
    )
    assert move.status_code == 200

    board = client.get("/api/pipeline/board").json()
    contacted_col = next(c for c in board if c["name"] == "Contacted")
    assert any(item["id"] == lead["id"] for item in contacted_col["leads"])
