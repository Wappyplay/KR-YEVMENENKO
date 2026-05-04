from google import genai
from config import GOOGLE_AI_KEY

client = genai.Client(api_key=GOOGLE_AI_KEY)


def ask_ai(text: str) -> str:
    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=text
        )
        return response.text or "⚠️ Empty response"
    except Exception as e:
        return f"AI error: {e}"