import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

username = "pavan"
password = "pavan123"
hashed_pw = generate_password_hash(password)

cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_pw))
conn.commit()
conn.close()

print("✅ User 'pavan' added successfully.")
