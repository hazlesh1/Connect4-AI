import json
import os

F = os.path.join(os.path.dirname(__file__), "stats.json")

def load():
    if os.path.exists(F):
        try:
            with open(F, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return {"wins": 0, "losses": 0, "draws": 0}

def save(s):
    with open(F, "w") as f:
        json.dump(s, f)

# add win loss or draw
def add(k):
    s = load()
    s[k] += 1
    save(s)

def clear():
    save({"wins": 0, "losses": 0, "draws": 0})
