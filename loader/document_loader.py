import os

def load_single_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError("File not found!")

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()
