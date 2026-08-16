# ---------------------------------
# 1. Get an API key and put it in a .env file as API_KEY=...

# 2. Install openai
# pip install openai python-dotenv
# ---------------------------------

# ---------------------------------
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
        {"role": "system", "content": "What do you think 2 + 2 is?"},
    ],
)

message = response.choices[0].message.content
print(message)
# ---------------------------------

# the plans of the API key has been changed and I have finished my quota before even using it wow and hence I cannot run this program anymore