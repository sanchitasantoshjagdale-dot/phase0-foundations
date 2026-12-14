import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

def benchmark_call(label: str, prompt: str):
    start = time.perf_counter()
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(max_output_tokens=40)
    )
    elapsed = time.perf_counter() - start
    in_tok = response.usage_metadata.prompt_token_count
    out_tok = response.usage_metadata.candidates_token_count
    print(f"{label:<15} | Input tokens: {in_tok:<5} | Output tokens: {out_tok:<3} | Total time: {elapsed:.2f}s")

short_prompt = "Summarize what a KV cache does in one sentence."
long_context = ("A Transformer processes tokens in parallel using self-attention and a KV cache. " * 300)
long_prompt = long_context + "\n\nBased on the text above, summarize what a KV cache does in one sentence."

benchmark_call("Short Prompt", short_prompt)
benchmark_call("Long Prompt", long_prompt)