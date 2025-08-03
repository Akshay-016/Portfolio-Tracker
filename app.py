from flask import Flask, render_template, request, redirect, session, url_for
from collections import defaultdict
import sqlite3

app = Flask(__name__)
app.secret_key = 'Akshay@12'

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        email = request.form['email']
        contact = request.form['contact']

        if password != confirm_password:
            return "Passwords do not match. Please try again."


        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password, email, contact) VALUES (?, ?, ?, ?)", (username, password, email, contact))
        conn.commit()
        conn.close()
        return redirect('/login')
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect('/')
        else:
            error = "Enter correct details"
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')


@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM investments WHERE user_id=?", (session['user_id'],))
    data = cursor.fetchall()

    total = sum([row[2] for row in data])
    type_distribution = defaultdict(float)
    for row in data:
        type_distribution[row[3]] += row[2]
    for key in type_distribution:
        type_distribution[key] = round((type_distribution[key] / total) * 100, 2)

    conn.close()
    return render_template('index.html', data=data, total=total, distribution=type_distribution, username=session['username'])


@app.route('/add', methods=['POST'])
def add():
    if 'user_id' not in session:
        return redirect('/login')

    name = request.form['name']
    amount = float(request.form['amount'])
    type = request.form['type']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO investments (name, amount, type, user_id) VALUES (?, ?, ?, ?)",
                   (name, amount, type, session['user_id']))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/delete', methods=['POST'])
def delete():
    if 'user_id' not in session:
        return redirect('/login')

    investment_id = request.form['id']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM investments WHERE id=? AND user_id=?", (investment_id, session['user_id']))
    conn.commit()
    conn.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
