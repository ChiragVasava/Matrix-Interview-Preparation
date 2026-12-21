import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.mark.parametrize("length, expected", [
    (5.1, 200), (0, 422), (-1, 422)
])
def test_prediction(client, length, expected):
    data = {
        "sepal_length": length, "sepal_width": 3.5,
        "petal_length": 1.4, "petal_width": 0.2
    }
    response = client.post("/predict", json=data)
    assert response.status_code == expected
    if expected == 200:
        assert response.json() == {"species": "setosa"}
