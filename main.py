import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
model = "gemini-2.5-flash"

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not set.")

# instanse of gemini client
client = genai.Client(api_key=api_key)

contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

# response object
response = client.models.generate_content(model=model, contents=contents)

print(response.text)