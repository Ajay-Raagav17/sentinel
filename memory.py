import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_to_memory(prompt, result):
    data = load_memory()
    data.append({"prompt": prompt, "result": result})
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)
