
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "active"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_single_audit_endpoint():
    response = client.post(
        "/audit",
        json={
            "call_id": "CALL001",
            "agent_id": "AGENT001",
            "transcript": "We offer guaranteed returns",
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "flagged"
    assert data["risk_score"] == 70
    assert data["requires_human_review"] is True


def test_batch_audit_endpoint():
    response = client.post(
        "/audit/batch",
        json={
            "conversations": [
                {
                    "call_id": "CALL001",
                    "agent_id": "AGENT001",
                    "transcript": "Hello, how can I help?",
                },
                {
                    "call_id": "CALL002",
                    "agent_id": "AGENT001",
                    "transcript": "We offer guaranteed returns",
                },
            ]
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["total_calls"] == 2
    assert data["safe_calls"] == 1
    assert data["flagged_calls"] == 1


def test_invalid_request_is_rejected():
    response = client.post(
        "/audit",
        json={
            "call_id": "",
            "agent_id": "AGENT001",
            "transcript": "Hello",
        },
    )

    assert response.status_code == 422
