import urllib.request
import json
class UserSDK:
    def get_user(self, user_id):
        url=f"https://jsonplaceholder.typicode.com/users/{user_id}"
        with urllib.request.urlopen(url,timeout=10) as response:
            return json.loads(response.read())