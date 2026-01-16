import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt

def main():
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
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    # parse the arguments so that we can access them as properties from args object
    args = parser.parse_args()
    user_prompt = args.user_prompt
    verbose = args.verbose

    # Create list of messages with the user_prompt argument ast he first message from user
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    # GenerateContentResponse object
    response = client.models.generate_content(
        model=model,
        contents=messages,
        config = types.GenerateContentConfig(system_instruction=system_prompt, temperature=0)
    )
    usage_metadata = response.usage_metadata

    if usage_metadata is None:
        raise RuntimeError("Usage data is unavailable due to failed API request.")
    prompt_tokens = usage_metadata.prompt_token_count
    response_tokens = usage_metadata.candidates_token_count

    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")

    print(response.text)


if __name__ == "__main__":
    main()
