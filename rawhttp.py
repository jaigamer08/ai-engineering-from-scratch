import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    print("Sending request...")

    with urllib.request.urlopen(url, timeout=10) as response:
        print("Status:", response.status)
        data = json.loads(response.read())
        print("Username:", data["username"])

except Exception as e:
    print("Error:", e)