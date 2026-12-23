from sdktwo import UserSDK

client = UserSDK()

data = client.get_user(2)

print(data["name"])
print(data["email"])
print(data["address"]["city"])