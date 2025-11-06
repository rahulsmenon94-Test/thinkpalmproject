import requests
from utils.faker_data import generate_user
from utils.config_loader import load_config

config = load_config()

def test_dynamic_user_data():
    user = generate_user()
    response = requests.post(f"{config['base_url']}/post", json=user)
    assert response.status_code == 200
    assert response.json()["json"] == user