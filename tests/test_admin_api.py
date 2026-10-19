import pytest

from app import app as flask_app


@pytest.fixture
def client():
    flask_app.testing = True
    with flask_app.test_client() as client:
        yield client


def test_admin_summary(client):
    resp = client.get("/admin/api/summary")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, dict)
    assert "counts" in data
    counts = data["counts"]
    assert all(k in counts for k in ("models", "executors", "providers", "stations"))


def test_admin_models(client):
    resp = client.get("/admin/api/models")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "schema" in data and "models" in data
    assert isinstance(data["models"], list)
    if data["models"]:
        assert "id" in data["models"][0]


def test_admin_executors(client):
    resp = client.get("/admin/api/executors")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "schema" in data and "executors" in data
    assert isinstance(data["executors"], list)
    if data["executors"]:
        assert "model_id" in data["executors"][0]


def test_admin_providers(client):
    resp = client.get("/admin/api/providers")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "schema" in data and "providers" in data
    assert isinstance(data["providers"], list)
    if data["providers"]:
        assert "id" in data["providers"][0]


def test_admin_stations(client):
    resp = client.get("/admin/api/stations")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "schema" in data and "stations" in data
    assert isinstance(data["stations"], list)
    if data["stations"]:
        assert "id" in data["stations"][0]
