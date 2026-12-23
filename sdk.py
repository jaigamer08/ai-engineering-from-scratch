import os
from dotenv import load_dotenv
load_dotenv()
key=os.getenv("ANTHROPIC_KEY")
headers={
    "content-type":"application/json",
    "x-api-key":key
}
print(headers["content-type"])
print(bool(headers["x-api-key"]))