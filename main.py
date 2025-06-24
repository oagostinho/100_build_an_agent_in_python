import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai
client = genai.Client(api_key=api_key)

result = client.models.generate_content(model="gemini-2.0-flash-001", 
                               contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")


print(result.text)
print(result.usage_metadata)
print(f'Prompt tokens: {result.usage_metadata.prompt_token_count}')
print(f'Candidates tokens: {result.usage_metadata.candidates_token_count}')
print(f'Total tokens: {result.usage_metadata.total