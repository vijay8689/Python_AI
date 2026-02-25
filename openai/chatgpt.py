import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

#print("OPENAI_API_KEY:", os.getenv("OPENAI_API_KEY"))

# The OpenAI client automatically looks for the OPENAI_API_KEY
# environment variable once it's loaded by load_dotenv()
client = OpenAI()

# Example API call
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Explain about go programming language in brief."}]
)

print(response.choices[0].message.content)
