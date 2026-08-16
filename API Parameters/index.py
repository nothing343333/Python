from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
if not api_key:
    raise SystemExit("API_KEY is not set. Add it to your .env file.")

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a language translator"},
        {"role": "user", "content": "Translate English To Chines: Animal"},
    ],
    max_tokens=200,
    stop="5",
    n=10,
)

message = response.choices[0].message.content
print(message)
# print(response)
