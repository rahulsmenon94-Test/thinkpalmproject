@retry(retries=3)
def test_post_user_data():
    user = generate_user()
    response = requests.post(f"{BASE_URL}/post", json=user)
    assert response.json()["json"]["email"] == user["email"]