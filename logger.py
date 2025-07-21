import os

def log(text):
    os.makedirs("logs", exist_ok=True)  # ✅ Create 'logs' folder if it doesn't exist
    with open("logs/log.txt", "a") as f:
        f.write(text + "\n")

