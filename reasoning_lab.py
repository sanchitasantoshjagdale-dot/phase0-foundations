from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

# 1. Concept 08: Few-shot classification
few_shot_prompt = """Classify the user message into exactly one label: [BILLING, BUG, FEATURE].

Message: "My card was charged twice this month." -> Label: BILLING
Message: "The login button freezes on Safari." -> Label: BUG
Message: "Can you add dark mode to the dashboard?" -> Label: FEATURE
Message: "Exporting a CSV throws a 500 error." -> Label:"""

res_few = client.models.generate_content(
    model=MODEL,
    contents=few_shot_prompt,
    config=types.GenerateContentConfig(temperature=0.0, max_output_tokens=10)
)
print("Few-shot classification:", res_few.text.strip())

# 2. Concept 09: Chain of Thought (CoT) on multi-step logic
cot_prompt = """A database cluster has 3 nodes, each handling 400 queries/sec.
If traffic increases by 50% and 1 node goes offline for maintenance,
how many queries/sec must each remaining node handle?

Think step-by-step before giving the final answer."""

res_cot = client.models.generate_content(
    model=MODEL,
    contents=cot_prompt,
    config=types.GenerateContentConfig(temperature=0.0)
)
print("\n--- Chain of Thought ---")
print(res_cot.text.strip())