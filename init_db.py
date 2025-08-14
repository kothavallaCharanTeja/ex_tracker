import sqlite3
import os
from werkzeug.security import generate_password_hash

# Delete old DB if exists
if os.path.exists("expenses.db"):
    os.remove("expenses.db")

# Create new DB and tables
conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

# Create users table
cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    )
""")

# Create expenses table with user_id
cur.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
""")

# Add a test user
# cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", ('admin', 'admin123'))

hashed_pw = generate_password_hash('admin123')
cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", ('admin', hashed_pw))
conn.commit()
conn.close()

print("Database initialized successfully.")
