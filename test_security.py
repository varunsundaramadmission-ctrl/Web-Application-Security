import pytest
from app import create_app


@pytest.fixture()
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.sqlite"),
        "SECRET_KEY": "test-secret",
    })
    return app.test_client()


def login(client):
    return client.post("/login", data={"username": "student", "password": "LearnSecure123!"}, follow_redirects=True)


def test_dashboard_requires_login(client):
    assert client.get("/dashboard").status_code == 401


def test_valid_login_opens_dashboard(client):
    response = login(client)
    assert response.status_code == 200
    assert b"You are authenticated" in response.data


def test_regular_user_cannot_access_admin(client):
    login(client)
    assert client.get("/admin").status_code == 403


def test_security_headers_are_present(client):
    response = client.get("/")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "Content-Security-Policy" in response.headers


def test_invalid_username_is_rejected(client):
    response = client.post("/login", data={"username": "bad name", "password": "x"})
    assert response.status_code == 400
