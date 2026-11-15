import pytest
from hello import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.data.decode("utf-8") == "Hello World"

def test_square_valid(client):
    response = client.get("/api/square?number=7")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["square"] == 49

def test_square_invalid_string(client):
    response = client.get("/api/square?number=apple")
    assert response.status_code == 400
    json_data = response.get_json()
    assert "error" in json_data

def test_cube_valid(client):
    """Test that 3 cubed returns 27."""
    response = client.get("/api/cube?number=3")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["cube"] == 27