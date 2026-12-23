import os
from dotenv import load_dotenv
load_dotenv()
key=os.getenv("ANTHROPIC_KEY")
if key:
    print("API Key found.")
else:
    print("API Key not found. Please set the API_KEY environment variable.")