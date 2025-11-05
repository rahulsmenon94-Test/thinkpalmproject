import requests

headers = {
    'Accept': 'application/json'
}

payload = {
    "message": "Hello from Rahul"
}

response = requests.post("https://httpbin.org/post", headers=headers, json=payload)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())