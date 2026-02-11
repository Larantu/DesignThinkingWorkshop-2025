import requests

response = requests.get("http://192.168.0.101:5000/", headers={"X-API-KEY": "fghq38fq9g38frb9q2f9qpfh9q8"})

print("Server response:", response.text, response.status_code)