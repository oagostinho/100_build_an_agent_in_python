import os,sys
from dotenv import load_dotenv
from google.genai import types
from google import genai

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

#print("Generating response...")
result = client.models.generate_content(model="gemini-2.0-flash-001", 
                                        contents=messages)

print(result.text)
#print(result.usage_metadata)
if has_verbose:
    print(f'Prompt tokens: {result.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {result.usage_metadata.candidates_token_count}')