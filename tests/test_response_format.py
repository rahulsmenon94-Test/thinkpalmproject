import requests


def test_json_response():
    response = requests.get(f"{BASE_URL}/json")
    assert response.status_code == 200
    assert response.headers["Content-Type"] == "application/json"