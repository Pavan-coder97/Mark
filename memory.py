import json
import os

FILE_NAME = "memory.json"


def load_memory():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


def save_memory(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)