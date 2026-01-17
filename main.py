import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_functions import available_functions, call_function
from config import MAX_ITERATIONS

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

    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt, temperature=0
    )

    for _ in range(MAX_ITERATIONS):
        # GenerateContentResponse object
        response = client.models.generate_content(
            model=model,
            contents=messages,
            config = config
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

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # Check if function_calls is None
        if response.function_calls:
            function_responses = []
            # Loop through list of FunctionCall objects
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)

                # should be non-empty list
                parts = function_call_result.parts
                if not parts:
                    raise Exception("Error: types.Content returned from function's call doesn't have non-empty parts list.")
                
                # should be FunctionResponse object
                function_response = function_call_result.parts[0].function_response
                if not function_response:
                    raise Exception("Error: First element of types.Content parts list is not a valid FunctionResponse object.")
                
                # should be asctual function result
                response = function_call_result.parts[0].function_response.response
                if not response:
                    raise Exception("Error: The resulting FunctionResponse.response is None.")
                
                function_responses.append(parts[0])
                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            print(response.text)
            return
    print("LLM was unable to produce response in {MAX_ITERATIONS} iterations.")
    exit(1)

if __name__ == "__main__":
    main()
