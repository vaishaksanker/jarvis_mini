from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text

    except Exception as e:

        if "429" in str(e):
            return "Sorry, my Gemini API quota has been exceeded. Please try again later."

        if "503" in str(e):
            return "Gemini servers are busy right now."

        return "I encountered an error while processing your request."