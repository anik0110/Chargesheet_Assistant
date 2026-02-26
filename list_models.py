import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

print("Listing accessible models for your key...")
# The new method is just .list()
for m in client.models.list():
    print(f"-> {m.name}")