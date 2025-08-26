"""pytest fixtures."""

from collections.abc import Generator

import pytest
from pydantic import BaseModel
from fastapi.testclient import TestClient

from app.main import app


class DataStore(BaseModel):
    test_data: str


@pytest.fixture(scope="session")
def client() -> Generator:
    """Create a test client for the app."""
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="session")
def test_data_store() -> DataStore:  # type: ignore
    return DataStore()
