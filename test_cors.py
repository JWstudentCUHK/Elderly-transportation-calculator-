import requests

url = "https://nominatim.openstreetmap.org/search?q=Central+Hong+Kong&format=json"
headers = {
    "Origin": "https://jwstudentcuhk.github.io",
    "User-Agent": "HK-Elderly-Transport-App/1.0"
}

# OPTIONS request
try:
    res = requests.options(url, headers=headers)
    print("OPTIONS headers:", res.headers)
except Exception as e:
    print("OPTIONS error:", e)

# GET request
try:
    res = requests.get(url, headers=headers)
    print("GET headers:", res.headers)
    print("Access-Control-Allow-Origin:", res.headers.get("Access-Control-Allow-Origin"))
except Exception as e:
    print("GET error:", e)
