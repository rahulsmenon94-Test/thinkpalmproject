def test_headers_echo():
    headers = {"X-Test-Header": "RahulQA"}
    response = requests.get(f"{BASE_URL}/headers", headers=headers)
    assert response.json()["headers"]["X-Test-Header"] == "RahulQA"