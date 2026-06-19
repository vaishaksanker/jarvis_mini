from datetime import datetime
import os

os.makedirs("logs", exist_ok=True)

def log_conversation(user, response):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("logs/conversation_log.txt", "a", encoding="utf-8") as file:
        file.write(f"\n[{timestamp}]\n")
        file.write(f"User: {user}\n")
        file.write(f"Jarvis: {response}\n")