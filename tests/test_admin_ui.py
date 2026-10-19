import pytest

from app import app as flask_app


@pytest.fixture
def client():
    flask_app.testing = True
    with flask_app.test_client() as client:
        yield client


def test_admin_pages_exist(client):
    for path in ['/admin', '/admin/models', '/admin/providers', '/admin/stations', '/admin/executors']:
        resp = client.get(path)
        assert resp.status_code == 200
        text = resp.get_data(as_text=True)
        assert 'Loading' in text or '<table' in text
