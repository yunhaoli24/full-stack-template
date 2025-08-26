"""Test the base API endpoints."""

from fastapi.testclient import TestClient

from app import __version__
from app.core import settings


def test_get_version(client: TestClient):
    """Test the version endpoint."""
    r = client.get(f"{settings.API_STR}/ping/version").json()
    assert r["status"] == 200
    assert r["data"] == __version__


def test_ping(client: TestClient):
    """Test the ping endpoint."""
    r = client.get(f"{settings.API_STR}/ping/").json()
    assert r["status"] == 200


def test_http_exception_handler(client: TestClient):
    """Test the HTTP exception handler."""
    r = client.get("/404").json()
    assert r["status"] == 404
    assert r["message"] == "Not Found"
