import os
import sqlite3
import hashlib

SECRET_API_KEY = os.environ.get("SECRET_API_KEY", "NOT_SET")

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_db():
    conn = sqlite3.connect("users_secure.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    cursor.execute("DELETE FROM users")
    cursor.execute("INSERT INTO users VALUES (?, ?)", ("admin", hash_password("admin123")))
    conn.commit()
    conn.close()

def login(username, password ):
    conn = sqlite3.connect("users_secure.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username,hash_password(password)))
    user = cursor.fetchone()
    conn.close()
    return user

setup_db()
print("Normal login test:", login("admin", "wrongpassword"))
print("SQL Injection test:", login("admin' OR '1'='1", "anything"))
print("Valid login test :", login ("admin", "admin123"))