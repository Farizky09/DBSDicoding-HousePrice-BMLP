import requests
import json

# Load data dari file JSON
with open("data.json") as f:
    data = json.load(f)

# Kirim request ke API
response = requests.post(
    "http://127.0.0.1:5000/predict",
    json=data
)

print("Status Code:", response.status_code)
print("Response:", response.json())