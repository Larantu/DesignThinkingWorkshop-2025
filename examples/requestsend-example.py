import requests
import base64

path = "C:/Users/vilho/OneDrive/Tiedostot/Koodit/phyton/Octomeca/examples/pallet.jpg"

with open(path, "rb") as f:
    jpeg_data = f.read()

json_obj = {
    "error": "QA_ERROR1",
    "image": base64.b64encode(jpeg_data).decode("utf-8")
}

r = requests.post("http://127.0.0.1:5000/errors/send_error", json=json_obj, headers={"X-API-KEY": "fghq38fq9g38frb9q2f9qpfh9q8"})

if r.status_code != 200:
    raise Exception(f"Error sending the image, error code {r.status_code}: {r.reason}")

