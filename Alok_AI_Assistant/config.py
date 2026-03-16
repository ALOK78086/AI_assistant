import json

with open("memory.json", "r", encoding="utf-8") as f:
    MEMORY = json.load(f)

USER_NAME = MEMORY["name"]
ASSISTANT_NAME = MEMORY["assistant_name"]
COMMON_FOLDERS = MEMORY["common_folders"]