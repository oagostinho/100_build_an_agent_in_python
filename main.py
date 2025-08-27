import os,sys
import json
from dotenv import load_dotenv
from google.genai import types
from google import genai
from functions.get_files_info import schema_get_files_info, available_functions, get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

## Def Functions
def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    
    # Check if args is a string or already a dict
    if isinstance(function_call_part.args, str):
        function_args = json.loads(function_call_part.args)
    else:
        function_args = function_call_part.args
        
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    # Add working_directory to function_args
    function_args["working_directory"] = "./calculator"
    
    # Handle special cases for different functions
    if function_name == "get_files_info" and function_args.get("directory") == "calculator":
        # If directory is 'calculator', set it to '.' since we're already in the calculator directory
        function_args["directory"] = "."
    
    elif function_name == "get_file_content":
        if function_args.get("file_path", "").startswith("calculator/"):
            # Remove 'calculator/' prefix if it exists
            function_args["file_path"] = function_args["file_path"][11:]  # Remove 'calculator/' (11 chars)
    
    elif function_name == "run_python_file":
        if function_args.get("file_path", "").startswith("calculator/"):
            # Remove 'calculator/' prefix if it exists
            function_args["file_path"] = function_args["file_path"][11:]  # Remove 'calculator/' (11 chars)
    
    if function_name == "get_files_info":
        result = get_files_info(**function_args)
    elif function_name == "get_file_content":
        result = get_file_content(**function_args)
    elif function_name == "run_python_file":
        result = run_python_file(**function_args)
    elif function_name == "write_file":
        result = write_file(**function_args)
    else:
        result = f"Error: Unknown function: {function_name}"
    
    # Return the result as types.Content with function_response
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )
#Constants
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

##Setup Environement
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

## Client
client = genai.Client(api_key=api_key)

# Ensure that the correct number of arguments is provided 
if len(sys.argv) < 2: 
  print("Usage: python script.py <prompt_llm> --verbose (optional)") 
  sys.exit(1) 

# Retrieve the script name and the two numbers from sys.argv 
script_name = sys.argv[0] 
user_prompt = sys.argv[1]
has_verbose = len(sys.argv) == 3 and sys.argv[2] == "--verbose"

if has_verbose:
    print(f"User prompt: {user_prompt}")

## Generate content
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

# Continue conversation until no more function calls are needed
while True:
    #print("Generating response...")
    result = client.models.generate_content(model="gemini-2.0-flash-001", 
                                            contents=messages,
                                            config=types.GenerateContentConfig(
                                            tools=[available_functions],
                                             system_instruction=system_prompt,
                                            ))  

    # Print the assistant's text response if any
    if result.text:
        print(result.text)
    
    # Add the assistant's response to messages
    assistant_parts = []
    if result.text:
        assistant_parts.append(types.Part(text=result.text))
    
    # Handle function calls
    if result.function_calls:
        # Add function calls to assistant's response
        function_response_parts = []
        for function_call in result.function_calls:
            assistant_parts.append(types.Part(function_call=function_call))
            print(f"Function call: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call, has_verbose)
            
            # Check if the response has the expected structure
            if not hasattr(function_call_result, 'parts') or len(function_call_result.parts) == 0:
                raise Exception("Fatal error: Function call result does not have expected parts structure")
            
            if not hasattr(function_call_result.parts[0], 'function_response') or not hasattr(function_call_result.parts[0].function_response, 'response'):
                raise Exception("Fatal error: Function call result does not have expected function_response.response structure")
            
            # If verbose is set, print the result
            if has_verbose:
                print(f"-> {function_call_result.parts[0].function_response.response['result']}")
            else:
                print(function_call_result.parts[0].function_response.response['result'])
            
            # Collect function response parts
            function_response_parts.extend(function_call_result.parts)
        
        # Add assistant's response with function calls to messages
        messages.append(types.Content(role="model", parts=assistant_parts))
        
        # Add all function call results as a single message
        messages.append(types.Content(role="tool", parts=function_response_parts))
        
        # Continue the loop to get the next response
        continue
    else:
        # No function calls, add final assistant response and break
        if assistant_parts:
            messages.append(types.Content(role="model", parts=assistant_parts))
        break
#print(result.usage_metadata)
if has_verbose:
    print(f'Prompt tokens: {result.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {result.usage_metadata.candidates_token_count}')