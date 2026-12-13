import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

def ask_gemini(question: str) ->str:
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=question)
        print("\nUsage:")
        print(f"Input tokens:  {response.usage_metadata.prompt_token_count}")
        print(f"Output tokens: {response.usage_metadata.candidates_token_count}")
        return response.text
    except Exception as error:
        return f"API call failed : {error}"

user_question = input("Ask a question: ")
response = ask_gemini(user_question)
print("Reply:\n", response)

