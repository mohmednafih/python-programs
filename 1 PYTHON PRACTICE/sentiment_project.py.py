


import requests

url = "PASTE_YOUR_AMAZON_PRODUCT_URL_HERE"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.text[:1000])