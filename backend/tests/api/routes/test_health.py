from fastapi.testclient import TestClient


def test_health_reports_distinct_request_ids(client: TestClient) -> None:
    first = client.get("/health")
    second = client.get("/health")
    assert first.status_code == second.status_code == 200
    assert first.json() is True
    assert first.headers["x-request-id"] != second.headers["x-request-id"]
