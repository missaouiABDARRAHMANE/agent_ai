import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print("🔑 Loaded key:", api_key[:8], "...")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")
response = model.generate_content("Hello Gemini! Say hi back.")
print("✅ Gemini says:", response.text)
