import os
from dotenv import load_dotenv
from google import genai

from app.fallback_handler import fallback_response

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_answer(query, contexts):

    context_text = "\n\n".join(contexts)

    prompt = f"""
You are a senior financial analyst.

Answer ONLY using the context below.

If answer is not present, say: Not found in documents.

CONTEXT:
{context_text}

QUESTION:
{query}

Give a precise financial answer with numbers if available.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        fallback = fallback_response([{"content": c} for c in contexts])
        return fallback["answer"]