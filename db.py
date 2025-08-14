# import sqlite3

# def init_db():
#     conn = sqlite3.connect('expenses.db')
#     cur = conn.cursor()
    
#     # Create expenses table
#     cur.execute('''
#         CREATE TABLE IF NOT EXISTS expenses (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             date TEXT,
#             category TEXT,
#             amount REAL
#         )
#     ''')

#     # Create users table
#     cur.execute('''
#         CREATE TABLE IF NOT EXISTS users (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             username TEXT NOT NULL,
#             password TEXT NOT NULL
#         )
#     ''')

#     # Insert a test user (only once)
#     cur.execute("SELECT * FROM users WHERE username = ?", ('admin',))
#     if not cur.fetchone():
#         cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", ('admin', 'admin123'))

#     conn.commit()
#     conn.close()

# if __name__ == '__main__':
#     init_db()
