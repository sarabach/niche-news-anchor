import google.generativeai as genai
import os
from dotenv import load_dotenv

# If I have issues with Gemini models- I can run this script to print out the list of all AI brains I am allowed to use with my API key. 

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

print("Listing available models...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
except Exception as e:
    print(f"Error: {e}")
