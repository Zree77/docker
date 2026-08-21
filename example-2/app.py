import requests

response = requests.get("https://httpbin.org/get")
print(f"Status Code: {response.status_code}")
