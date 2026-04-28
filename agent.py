import os

def run_command(command: str) -> str:
    try:
        output = os.popen(command).read()
        return output if output else "✔️ בוצע בהצלחה"
    except Exception as e:
        return f"שגיאה: {e}"


def agent(goal: str) -> str:
    print("🎯 מטרה:", goal)

    # הבנת הכוונה
    if "רשימת קבצים" in goal:
        print("📂 מציג קבצים בתיקייה...")
        return run_command("dir" if os.name == "nt" else "ls")

    elif "צור תיקייה" in goal:
        folder_name = goal.replace("צור תיקייה ", "")
        print(f"📁 יוצר תיקייה בשם {folder_name}...")
        return run_command(f"mkdir {folder_name}")

    elif "מחק קובץ" in goal:
        file_name = goal.replace("מחק קובץ ", "")
        print(f"🗑️ מוחק קובץ {file_name}...")
        return run_command(f"del {file_name}" if os.name == "nt" else f"rm {file_name}")

    return "לא יודע איך לבצע את המשימה"


# שימושים לדוגמה:
print(agent("רשימת קבצים"))
print(agent("צור תיקייה test_folder"))