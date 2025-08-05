from flask import Flask, render_template, request
import sqlite3
from datetime import datetime
import os

import Chatbot

app = Flask(__name__)

# Ensure DB exists
if not os.path.exists('chatbot.db'):
    conn = sqlite3.connect('chatbot.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE chatlog (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_input TEXT,
        bot_response TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get', methods=['POST'])
def get_bot_response():
    user_input = request.form['msg']
    bot_response = Chatbot.generate_response(user_input)

    conn = sqlite3.connect('chatbot.db')
    c = conn.cursor()
    c.execute("INSERT INTO chatlog (user_input, bot_response, timestamp) VALUES (?, ?, ?)", (user_input, bot_response, datetime.now()))
    conn.commit()
    conn.close()

    return bot_response

if __name__ == '__main__':
    app.run(debug=True)
