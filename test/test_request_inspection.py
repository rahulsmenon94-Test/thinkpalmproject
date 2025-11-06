import requests
from utils.retry import retry
from utils.config_loader import load_config

config = load_config()

@retry(max_attempts=config['max_retries'])
def test_post_request_inspection():
    payload = {"key": "123"}
    response = requests.post(f"{config['base_url']}/post", json=payload)
    assert response.status_code == 200
    assert response.json()["json"] == payload