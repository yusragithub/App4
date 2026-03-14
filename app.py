from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("" \
    "CREATE TABLE IF NOT EXISTS users (" \
    "username TEXT PRIMARY KEY," \
    "password TEXT)")

    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(
        'SELECT * FROM users WHERE username=? AND password=?',
        (username, password)
    )
    user = cursor.fetchone()
    conn.close()

    if user: return redirect(url_for('welcome'))
    else:
        flash('Invalid username or password')
        return redirect(url_for('index'))
    
@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/signup_user', methods=['POST'])
def signup_user():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username=?', (username,))
    if cursor.fetchone():
        flash('User already exists')
        conn.close()
        return redirect(url_for('signup'))
    cursor.execute(
        'INSERT INTO users VALUES (?, ?)',
        (username, password)
    )

    conn.commit()
    conn.close()

    flash('Signup Successful! Please login.')
    return redirect(url_for('index'))

@app.route('/welcome')
def welcome():
    return render_template('welcome.html')

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)