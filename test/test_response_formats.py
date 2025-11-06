import requests
from utils.config_loader import load_config

config = load_config()

def test_json_response_format():
    response = requests.get(f"{config['base_url']}/json")
    assert response.status_code == 200
    assert response.headers["Content-Type"] == "application/json"