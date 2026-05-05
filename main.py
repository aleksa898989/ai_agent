import argparse
import os
import sys
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError, ServerError
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError(
        "GEMINI_API_KEY not found. Please set it in your .env file."
    )

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = genai.Client(api_key=api_key)

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for i in range(20):
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0,
                    tools=[available_functions],
                ),
            )
            break
        except (ClientError, ServerError) as e:
            if attempt < 2:
                time.sleep(65)
            else:
                raise

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if not response.function_calls:
        print(response.text)
        break

    function_responses = []
    for fc in response.function_calls:
        function_call_result = call_function(fc, verbose=args.verbose)

        if not function_call_result.parts:
            raise RuntimeError("Function call result has no parts.")
        if function_call_result.parts[0].function_response is None:
            raise RuntimeError("Function call result has no function response.")
        if function_call_result.parts[0].function_response.response is None:
            raise RuntimeError("Function call result has no response.")

        function_responses.append(function_call_result.parts[0])

        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

    messages.append(types.Content(role="user", parts=function_responses))
else:
    print("Max iterations reached. The agent could not complete the task.")
    sys.exit(1)
