import pytest
from app.main import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_hello_world(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.data == b'Hello World'

def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b''

def test_hello_world_method_not_allowed(client):
    response = client.post('/')
    assert response.status_code == 405

def test_health_method_not_allowed(client):
    response = client.post('/health')
    assert response.status_code == 405