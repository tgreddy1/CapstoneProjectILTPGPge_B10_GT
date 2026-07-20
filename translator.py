import os
from dotenv import load_dotenv
from google import genai
import time
import streamlit as st

# Load environment variables
load_dotenv()

# Get Gemini API key
#API_KEY = os.getenv("GEMINI_API_KEY") -- If you use .env
API_KEY = st.secrets["GEMINI_API_KEY"]

# Initialize Gemini client
if API_KEY:
    client = genai.Client(api_key=API_KEY)
else:
    client = None

def translate_text(text, source_language, target_language):
    """
    Translate text from source language to target language using Gemini API
    """
    if not client:
        raise Exception("Gemini API key not found.")
    prompt = f"""
You are a professional translator.
Translate the following text:

Source Language:
{source_language}

Target Language:
{target_language}

Instructions:
- Translate accurately.
- Preserve the original meaning.
- Preserve names, numbers, and formatting.
- Return only the translated text.
- Do not add explanations.

Text:
{text}
"""
#    retries =1
#    for attempt in range(retries):
#        try:
    response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
            )
    if response.text:
                return response.text.strip()
    else:
        raise Exception("No translation returned from Gemini.")
 #       except Exception as e:
 #           if "429" in str(e) or "quota" in str(e).lower():
 #               wait_time = (attempt + 1) * 10
 #               time.sleep(wait_time)
 #           else:
 #               raise e
 #   raise Exception("Translation service is busy. Please try again later." )