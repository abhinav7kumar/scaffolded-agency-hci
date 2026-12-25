"""Uses ONE request to check your key. Run: python test_key.py"""
import getpass
from google import genai

key = getpass.getpass("Paste your new Gemini key (hidden): ")
r = genai.Client(api_key=key).models.generate_content(
    model="gemini-3.5-flash-lite", contents="Reply with OK")
print("Key works:", r.text)
