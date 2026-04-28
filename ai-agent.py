import os
from dotenv import load_dotenv
import requests

# טוען את הקובץ
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def ask_ai(question):
    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    data = {
        "contents": [{
            "parts": [{
                "text": question
            }]
        }]
    }
    
    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    
    # מחלץ את התשובה
    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return result

print(ask_ai("מה זה Agent?"))