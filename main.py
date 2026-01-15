import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
model = "gemini-2.5-flash"

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not set.")

# instanse of gemini client
client = genai.Client(api_key=api_key)

# create parser object
parser = argparse.ArgumentParser(description="Chatbot")
# define the arguments we want to accept
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

# GenerateContentResponse object
response = client.models.generate_content(model=model, contents=messages)
usage_metadata = response.usage_metadata

if usage_metadata is None:
    raise RuntimeError("Usage data is unavailable due to failed API request.")
prompt_tokens = usage_metadata.prompt_token_count
response_tokens = usage_metadata.candidates_token_count

print(f"Prompt tokens: {prompt_tokens}")
print(f"Response tokens: {response_tokens}")
print(response.text)