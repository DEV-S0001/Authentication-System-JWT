import sqlite3
import bcrypt
import jwt
from datetime import datetime, timedelta

# ===== CONFIG - YOUR UNIQUE SECRET KEY =====
SECRET_KEY = "4ef4d3620c79d9a631d3d447984431ecdb4f7bdafd992f046e8029afbefb7102"
ALGORITHM = "HS256"
TOKEN_EXPIRE_HOURS = 24

DB_NAME = "users.db"


# ===== DATABASE SETUP =====
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            hashed_password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """
    )
    conn.commit()
    conn.close()


# ===== SECURITY FUNCTIONS =====
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())


def create_jwt(username: str) -> str:
    payload = {
        "sub": username,
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(hours=TOKEN_EXPIRE_HOURS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_jwt(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        return {"error": "Token expired - login again"}
    except jwt.InvalidTokenError:
        return {"error": "Invalid token"}


def get_user(username: str):
    """Get user with proper row factory"""
    username = username.strip()
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username = ?", (username,))
    user_row = c.fetchone()
    conn.close()
    return dict(user_row) if user_row else None


def create_user(username: str, email: str, password: str):
    username = username.strip()
    email = email.strip()
    hashed_pw = hash_password(password)

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(
        "INSERT INTO users (username, email, hashed_password) VALUES (?, ?, ?)",
        (username, email, hashed_pw),
    )
    conn.commit()
    conn.close()
