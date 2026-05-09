from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

print(os.getenv("base_url"))
print(os.getenv("model"))
print(os.getenv("api_key"))
client = OpenAI(
    base_url=os.getenv("base_url"),
    api_key=os.getenv("api_key")
)

response= client.chat.completions.create(
    model=os.getenv("model"),
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What time is it now in Tehran?"}
    ],   
)

print(response) 
