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

    conn.comit()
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