import requests
import json

payload = {
    "level_id": 1,
    "answers": {"1": "A"},
    "question_ids": [1, 2, 3]
}

response = requests.post("http://localhost:8000/api/submit-attempt/", json=payload)
print("Status Code:", response.status_code)
print("Response:", response.text)
