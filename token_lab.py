import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

samples = {
    "Plain English": "Artificial intelligence engineers build reliable software systems on top of foundation models.",
    "Pretty JSON": json.dumps({"role": "engineer", "skills": ["Python", "SQL", "LLMs"], "active": True}, indent=4),
    "Compact JSON": json.dumps({"role": "engineer", "skills": ["Python", "SQL", "LLMs"], "active": True}, separators=(",", ":")),
    "Marathi": "कृत्रिम बुद्धिमत्ता अभियंते मोठ्या भाषा मॉडेल्सचा वापर करून विश्वासार्ह सॉफ्टवेअर तयार करतात."
}

for label, text in samples.items():
    # Ask Gemini's tokenizer to count tokens BEFORE generating anything (free & fast)
    token_info = client.models.count_tokens(model=MODEL, contents=text)
    print(f"{label:<15} | Characters: {len(text):<4} | Exact Tokens: {token_info.total_tokens}")