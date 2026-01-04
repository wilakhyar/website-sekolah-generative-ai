import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")

def load_users():
    if not os.path.exists(USERS_FILE):
        return []
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)

def login(username, password):
    users = load_users()
    for user in users:
        if user["username"] == username and user["password"] == password:
            return user
    return None

def add_user(username, password, role, kelas=None):
    users = load_users()

    for u in users:
        if u["username"] == username:
            return False

    users.append({
        "username": username,
        "password": password,
        "role": role,
        "kelas": kelas
    })

    save_users(users)
    return True
