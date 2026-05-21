import requests
import json

key = "AIzaSyCPthQeZfLuBdoX-GnD8XOCMNx7iWRgsoM"
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent?key={key}"
payload = {
    "model": "models/gemini-embedding-001",
    "content": {
        "parts": [{"text": "seafood"}]
    }
}
resp = requests.post(url, json=payload)
data = resp.json()
if "embedding" in data:
    print("Dimensions:", len(data["embedding"]["values"]))
else:
    print(data)
