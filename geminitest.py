import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_KEY"))
chat = client.chats.create(
    model="gemini-3.5-flash-lite"
    )
while True:
    prompt=input("enter anything:")
    if prompt.lower()=="exit":
        break
    response=chat.send_message(prompt)
    print(response.text)