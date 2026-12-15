from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

# 1. Compare Temperature 0.0 vs 1.5 across 3 runs
for temp in [0.0, 1.5]:
    print(f"\n--- Temperature {temp} ---")
    for i in range(3):
        res = client.models.generate_content(
            model=MODEL,
            contents="Invent a 3-word startup name for an AI database tool.",
            config=types.GenerateContentConfig(temperature=temp, max_output_tokens=15)
        )
        print(f"Run {i+1}: {res.text.strip()}")

# 2. Enforce a strict System Prompt boundary
strict_res = client.models.generate_content(
    model=MODEL,
    contents="Give me a recipe for chocolate cake.",
    config=types.GenerateContentConfig(
        system_instruction="You are a PostgreSQL DBA assistant. Refuse any non-database question in one sentence.",
        temperature=0.0
    )
)
print("\n--- System Prompt Guardrail ---")
print(strict_res.text.strip())