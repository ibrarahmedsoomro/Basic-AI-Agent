from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv("GEMINI_API_KEY")[:10])   # Sirf check karne ke liye

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
