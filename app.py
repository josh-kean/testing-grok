from flask import Flask, render_template, request, redirect, url_for, session
from flask_session import Session

app = Flask(__name__)
app.secret_key = 'super_secret_key'
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# Simple in-memory users for demo
users = {'testuser': 'password123'}

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('home'))
        else:
            return 'Invalid credentials'
    return render_template('login.html')

@app.route('/')
def home():
    if 'username' in session:
        #grok, modify sentence to also say "i hope you're having a great day"
        return f'Hello {session["username"]}!'
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
