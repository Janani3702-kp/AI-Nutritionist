import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

try:
    model = genai.GenerativeModel("gemini-flash-latest")
    print("Testing gemini-flash-latest...")
    response = model.generate_content("Hello")
    print("Response received:")
    print(response.text)
except Exception as e:
    print(f"Error: {e}")
