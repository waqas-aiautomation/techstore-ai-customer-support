
from google import genai
from config import GEMINI_API_KEY

print("Checking Gemini connection...")

if not GEMINI_API_KEY:
    print("ERROR: API key was not loaded from .env")
else:
    print("API key loaded successfully.")

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Reply with: Gemini is working!"
        )

        print("\nGemini response:")
        print(response.text)

    except Exception as error:
        print("\nGEMINI ERROR:")
        print(type(error).__name__)
        print(str(error))
