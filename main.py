import os 
import sys
from dotenv import load_dotenv # type: ignore
from google import genai
from google.genai import types # type: ignore
from config import system_prompt
from call_function import available_functions
from call_function import call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main():
    # Check if verbose flag is present
    verbose = "--verbose" in sys.argv
    
    # Filter out the --verbose flag from the arguments
    args = []
    for arg in sys.argv[1:]:
        if arg != "--verbose":
            args.append(arg)
    
    user_prompt = " ".join(args)  # Don't include --verbose in the prompt
    print(user_prompt)
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    if len(user_prompt) == 0:
        exit(1)
    i = 1
    for i in range(20):
        try:
            response = client.models.generate_content(
                model = "gemini-2.0-flash-001", contents = messages,
                config = types.GenerateContentConfig(
                    tools = [available_functions], system_instruction=system_prompt))
            if response.text is not None:
                print(response.text)
                break
           
            candidates = response.candidates
            for candidate in candidates:
                messages.append(candidate.content)
           
            if response.function_calls:
                fc = response.function_calls[0] 
                function_call_result = call_function(fc)
            
                # Check if we got a valid response
                if not function_call_result.parts or not function_call_result.parts[0].function_response:
                    raise Exception("Error: empty function call result")
            
                # Print the result if verbose flag is set
                if sys.argv[-1] == "--verbose":
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            if sys.argv[-1] == "--verbose":
                prompt_tokens = response.usage_metadata.prompt_token_count
                response_tokens = response.usage_metadata.candidates_token_count
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {prompt_tokens}")
                print(f"Response tokens: {response_tokens}")
            messages.append(function_call_result)
            i += 1
        except Exception as e:
            return f"ERROR: {e}"
        
    exit(0)



if __name__ == "__main__":
    main()
