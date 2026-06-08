import pytest
from app.main import app


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    with app.test_client() as client:
        yield client


def test_hello_world(client):
    """Test GET / returns 'Hello World' with status 200."""
    response = client.get('/')
    assert response.status_code == 200
    assert response.data.decode() == 'Hello World'


def test_health(client):
    """Test GET /health returns empty body with status 200."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b''
