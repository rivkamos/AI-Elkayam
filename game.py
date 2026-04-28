from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI

# 1. טעינת משתני סביבה מתוך .env
load_dotenv()

# 2. שליפת המפתח
api_key = os.getenv("GEMINI_API_KEY")

# 3. יצירת המודל (Gemini)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0.9
)

# 4. מצב משחק
state = {
    "location": "כניסה למערה",
    "inventory": []
}

# 5. לוגיקת המשחק
def play_turn(user_input, state):
    prompt = f"""
אתה מנהל משחק הרפתקה טקסטואלי.

מצב נוכחי:
מיקום: {state['location']}
ציוד: {state['inventory']}

פעולת המשתמש: {user_input}

הוראות:
1. תאר מה קורה בעולם המשחק
2. תן 2-3 אפשרויות להמשך
3. עדכן מצב אם צריך
4. שמור על סגנון קצר וכיפי
"""

    response = llm.invoke(prompt)
    return response.content


# 6. לולאת משחק
print("🎮 המשחק התחיל! כתוב פעולה או 'יציאה' לסיום\n")

while True:
    user_input = input("מה אתה עושה? ")

    if user_input == "יציאה":
        print("👋 המשחק הסתיים")
        break

    result = play_turn(user_input, state)
    print("\n" + result + "\n")