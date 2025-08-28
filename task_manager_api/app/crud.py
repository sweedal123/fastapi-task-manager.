import json
from pathlib import Path

DB_FILE = Path(__file__).parent / "tasks.json" 

def read_from_db(): 
    try: 
        with open(DB_FILE, "r") as f: 
            return json.load(f) 
    except FileNotFoundError: 
        return [] 
    
def store_to_db(data): 
    with open(DB_FILE, "w") as f: 
        json.dump(data, f, indent=2)


USER_FILE = Path(__file__).parent / "users.json"

def read_users():
    try:
        with open(USER_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def store_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=2)
