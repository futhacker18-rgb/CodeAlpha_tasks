import sqlite3

SECRET_API_KEY ="sk_live_987654321_SUPER_SECRET"

def setup_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    cursor.execute("DELETE FROM users")
    cursor.execute("INSERT INTO users VALUES('admin', 'admin123')")
    conn.commit()
    conn.close()

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()


    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}' "
    
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    
    return user

setup_db()
print("Normal login test:", login("admin", "wrongpassword"))
print("SQL Injection test:", login("admin' OR '1'='1", "anything"))
