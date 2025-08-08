import os
import sys
from functions.config import *
from functions.call_function import *
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    args = sys.argv[1:]
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    messages = [
        types.Content(role="user", parts=[types.Part(text=args[0])]),
    ]
    x = 0
    while x < 20:
        response = client.models.generate_content(model="gemini-2.0-flash-001",
                                    contents=messages,
                                    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
        
        for candidate in response.candidates:
            messages.append(candidate.content)
        
        if response.function_calls:
            call = response.function_calls[0]
            verbose = len(args) > 1 and args[1] == "--verbose"
            function_call_result = call_function(call, verbose)
            tool_response_message = types.Content(role="tool", parts=[types.Part(function_response=function_call_result.parts[0].function_response)])
            messages.append(tool_response_message)
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("No response")
        elif response.text:
            print(f"Final response:\n{response.text}")
            break
        x += 1
    
        

    if len(args) > 1 and args[1] == "--verbose":
        print((f"User prompt: {args[0]}\n"
            f"Prompt tokens: {response.usage_metadata.prompt_token_count}\n"
            f"Response tokens: {response.usage_metadata.candidates_token_count}"))



if __name__ == "__main__":
    main()
