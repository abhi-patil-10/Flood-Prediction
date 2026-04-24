import requests

url = "https://smartaxom.nesdr.gov.in/analytics/flood/waterlevelinfo"

try:
    r = requests.get(url, timeout=20)
    print("Status Code:", r.status_code)
except Exception as e:
    print("Request failed:", e)