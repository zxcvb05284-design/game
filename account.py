import json #015
import hashlib
import secrets
import hmac
from pathlib import Path

DB_PATH = Path(__file__).with_name("users.json")

def load_db():
    if not DB_PATH.exists():
        return {}
    with open(DB_PATH, "r", encoding = "utf-8") as f:
        return json.load(f)

def save_db(db):
    with open(DB_PATH, "w", encoding = "utf-8") as f:
        json.dump(db, f, ensure_ascii = False, indent = 4)


def make_password(password):
    salt = secrets.token_bytes(16)
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)
    return {"salt": salt.hex(), "hash": hashed.hex()}

def check_password(password, saved):
    salt = bytes.fromhex(saved["salt"])
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)
    return hmac.compare_digest(hashed.hex(), saved["hash"])