# # # from flask import Flask, render_template, request, redirect
# # # import csv
# # # import os

# # # app = Flask(__name__)
# # # csv_file = os.path.join(os.path.dirname(__file__), 'expenses.csv')

# # # @app.route('/')
# # # def home():
# # #     expenses = []
# # #     if os.path.exists(csv_file):
# # #         with open(csv_file, newline='') as f:
# # #             reader = csv.DictReader(f)
# # #             expenses = list(reader)
# # #     return render_template('index.html', expenses=expenses)

# # # @app.route('/add', methods=['GET', 'POST'])
# # # def add_expense():
# # #     if request.method == 'POST':
# # #         date = request.form['date']
# # #         category = request.form['category']
# # #         amount = request.form['amount']
# # #         with open(csv_file, 'a', newline='') as f:
# # #             writer = csv.writer(f)
# # #             if os.path.getsize(csv_file) == 0:
# # #                 writer.writerow(['date', 'category', 'amount'])  # Write header
# # #             writer.writerow([date, category, amount])
# # #         return redirect('/')
# # #     return render_template('add_expense.html')

# # # if __name__ == '__main__':
# # #     app.run(debug=True)


# # # """
# # # Then open your browser and visit http://127.0.0.1:5000 to test the app.


# # # """
# # from flask import Flask, render_template, request, redirect
# # import sqlite3

# # app = Flask(__name__)
# # @app.route('/')
# # def home():
# #     category_filter = request.args.get('category')
# #     date_filter = request.args.get('date')

# #     conn = sqlite3.connect('expenses.db')
# #     cur = conn.cursor()

# #     query = "SELECT * FROM expenses WHERE 1=1"
# #     params = []

# #     if category_filter:
# #         query += " AND category = ?"
# #         params.append(category_filter)
# #     if date_filter:
# #         query += " AND date = ?"
# #         params.append(date_filter)

# #     cur.execute(query, params)
# #     expenses = cur.fetchall()
# #     conn.close()

# #     # Convert to list of objects for template rendering
# #     expense_list = []
# #     for e in expenses:
# #         expense_list.append({
# #             'id': e[0],
# #             'date': e[1],
# #             'category': e[2],
# #             'amount': e[3]
# #         })

# #     return render_template('index.html', expenses=expense_list)


# # #! @app.route('/')
# # # def home():
# # #     conn = sqlite3.connect('expenses.db')
# # #     conn.row_factory = sqlite3.Row  # To access by column name in Jinja
# # #     cur = conn.cursor()
# # #     cur.execute("SELECT * FROM expenses")
# # #     expenses = cur.fetchall()
# # #     conn.close()
# # #!     return render_template('index.html', expenses=expenses)
# # # @app.route('/')
# # # def home():
# # #     conn = sqlite3.connect('expenses.db')
# # #     cur = conn.cursor()
# # #     cur.execute("SELECT * FROM expenses")
# # #     expenses = cur.fetchall()
# # #     conn.close()
# # #     return render_template('index.html', expenses=expenses)


# # @app.route('/add', methods=['GET', 'POST'])
# # def add_expense():
# #     if request.method == 'POST':
# #         date = request.form['date']
# #         category = request.form['category']
# #         amount = float(request.form['amount'])

# #         conn = sqlite3.connect('expenses.db')
# #         cur = conn.cursor()
# #         cur.execute("INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)",
# #                     (date, category, amount))
# #         conn.commit()
# #         conn.close()

# #         return redirect('/')
# #     return render_template('add_expense.html')

# # if __name__ == '__main__':
# #     app.run(debug=True)
# # @app.route('/edit/<int:id>', methods=['GET', 'POST'])
# # def edit_expense(id):
# #     conn = sqlite3.connect('expenses.db')
# #     cur = conn.cursor()

# #     if request.method == 'POST':
# #         date = request.form['date']
# #         category = request.form['category']
# #         amount = float(request.form['amount'])
# #         cur.execute("UPDATE expenses SET date = ?, category = ?, amount = ? WHERE id = ?",
# #                     (date, category, amount, id))
# #         conn.commit()
# #         conn.close()
# #         return redirect('/')

# #     cur.execute("SELECT * FROM expenses WHERE id = ?", (id,))
# #     expense = cur.fetchone()
# #     conn.close()
# #     return render_template('edit_expense.html', expense=expense)
# # @app.route('/delete/<int:id>')
# # def delete_expense(id):
# #     conn = sqlite3.connect('expenses.db')
# #     cur = conn.cursor()
# #     cur.execute("DELETE FROM expenses WHERE id = ?", (id,))
# #     conn.commit()
# #     conn.close()
# #     return redirect('/')
# # ✅ app.py
# from flask import Flask, render_template, request, redirect, session, url_for, flash
# from werkzeug.security import generate_password_hash, check_password_hash
# import sqlite3

# app = Flask(__name__)
# app.secret_key = 'your_secret_key'  # for session management


# # ---------- Home Route (With Filters) ----------
# @app.route('/')
# def home():
#     if 'user_id' not in session:
#         return redirect('/login')

#     category_filter = request.args.get('category')
#     date_filter = request.args.get('date')
#     user_id = session['user_id']

#     conn = sqlite3.connect('expenses.db')
#     cur = conn.cursor()

#     query = "SELECT * FROM expenses WHERE user_id = ?"
#     params = [user_id]

#     if category_filter:
#         query += " AND category = ?"
#         params.append(category_filter)
#     if date_filter:
#         query += " AND date = ?"
#         params.append(date_filter)

#     cur.execute(query, params)
#     expenses = cur.fetchall()
#     conn.close()

#     expense_list = []
#     for e in expenses:
#         expense_list.append({
#             'id': e[0],
#             'date': e[2],
#             'category': e[3],
#             'amount': e[4]
#         })

#     return render_template('index.html', expenses=expense_list)


# # ---------- Add Expense ----------
# @app.route('/add', methods=['GET', 'POST'])
# def add_expense():
#     if 'user_id' not in session:
#         return redirect('/login')

#     if request.method == 'POST':
#         date = request.form['date']
#         category = request.form['category']
#         amount = float(request.form['amount'])
#         user_id = session['user_id']

#         conn = sqlite3.connect('expenses.db')
#         cur = conn.cursor()
#         cur.execute("INSERT INTO expenses (user_id, date, category, amount) VALUES (?, ?, ?, ?)",
#                     (user_id, date, category, amount))
#         conn.commit()
#         conn.close()

#         return redirect('/')
#     return render_template('add_expense.html')


# # ---------- Edit Expense ----------
# @app.route('/edit/<int:id>', methods=['GET', 'POST'])
# def edit_expense(id):
#     conn = sqlite3.connect('expenses.db')
#     cur = conn.cursor()

#     if request.method == 'POST':
#         date = request.form['date']
#         category = request.form['category']
#         amount = float(request.form['amount'])
#         cur.execute("UPDATE expenses SET date = ?, category = ?, amount = ? WHERE id = ?",
#                     (date, category, amount, id))
#         conn.commit()
#         conn.close()
#         return redirect('/')

#     cur.execute("SELECT * FROM expenses WHERE id = ?", (id,))
#     expense = cur.fetchone()
#     conn.close()
#     return render_template('edit_expense.html', expense=expense)

# # ---------- Delete Expense ----------
# @app.route('/delete/<int:id>')
# def delete_expense(id):
#     conn = sqlite3.connect('expenses.db')
#     cur = conn.cursor()
#     cur.execute("DELETE FROM expenses WHERE id = ?", (id,))
#     conn.commit()
#     conn.close()
#     return redirect('/')
# # ---------- Add user registration route----------

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = generate_password_hash(request.form['password'])

#         conn = sqlite3.connect('expenses.db')
#         cur = conn.cursor()
#         try:
#             cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
#             conn.commit()
#         except sqlite3.IntegrityError:
#             flash("Username already exists.")
#             return redirect('/register')
#         conn.close()

#         return redirect('/login')
    
#     # Only render the form on GET (no password logic here)
#     return render_template('register.html')

# # ----------  Add login route ----------
# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     error = None
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']

#         conn = sqlite3.connect('expenses.db')
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
#         user = cur.fetchone()
#         conn.close()

#         if user:
#             session['user_id'] = user[0]
#             session['username'] = user[1]
#             return redirect('/')
#         else:
#             error = 'Invalid credentials. Please try again.'
#     return render_template('login.html', error=error)

# # ---------- . Add logout route----------

# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect('/login')


# if __name__ == '__main__':
#     app.run(debug=True)
from flask import Flask, render_template, request, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Replace with a strong secret key


# ---------- Home Route (Filters & User-Specific) ----------
@app.route('/')
def home():
    if 'user_id' not in session:
        return redirect('/login')

    category_filter = request.args.get('category')
    date_filter = request.args.get('date')
    user_id = session['user_id']

    conn = sqlite3.connect('expenses.db')
    cur = conn.cursor()

    query = "SELECT * FROM expenses WHERE user_id = ?"
    params = [user_id]

    if category_filter:
        query += " AND category = ?"
        params.append(category_filter)
    if date_filter:
        query += " AND date = ?"
        params.append(date_filter)

    cur.execute(query, params)
    expenses = cur.fetchall()
    conn.close()

    expense_list = []
    for e in expenses:
        expense_list.append({
            'id': e[0],
            'date': e[2],
            'category': e[3],
            'amount': e[4]
        })

    return render_template('index.html', expenses=expense_list)


# ---------- Add Expense ----------
@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        date = request.form['date']
        category = request.form['category']
        amount = float(request.form['amount'])
        user_id = session['user_id']

        conn = sqlite3.connect('expenses.db')
        cur = conn.cursor()
        cur.execute("INSERT INTO expenses (user_id, date, category, amount) VALUES (?, ?, ?, ?)",
                    (user_id, date, category, amount))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template('add_expense.html')


# ---------- Edit Expense ----------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect('expenses.db')
    cur = conn.cursor()

    if request.method == 'POST':
        date = request.form['date']
        category = request.form['category']
        amount = float(request.form['amount'])
        cur.execute("UPDATE expenses SET date = ?, category = ?, amount = ? WHERE id = ?",
                    (date, category, amount, id))
        conn.commit()
        conn.close()
        return redirect('/')

    cur.execute("SELECT * FROM expenses WHERE id = ?", (id,))
    expense = cur.fetchone()
    conn.close()
    return render_template('edit_expense.html', expense=expense)


# ---------- Delete Expense ----------
@app.route('/delete/<int:id>')
def delete_expense(id):
    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect('expenses.db')
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')


# ---------- Register ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        password = generate_password_hash(request.form['password'])


        conn = sqlite3.connect('expenses.db')
        cur = conn.cursor()
        try:
            cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
        except sqlite3.IntegrityError:
            flash("Username already exists.")
            return redirect('/register')
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# ---------- Login ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('expenses.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cur.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect('/')
        else:
            error = 'Invalid credentials. Please try again.'
    return render_template('login.html', error=error)


# ---------- Logout ----------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')


# ---------- Run App ----------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
