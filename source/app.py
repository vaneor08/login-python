from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

from config import config

app = Flask(__name__)

db = MySQL(app)

@app.route('/login')
def index():
    return redirect(url_for('login'))

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        print(request.form['email'])
        print(request.form['password'])
        return render_template('auth/login.html')
    else:
        return render_template ('auth/login.html')

if __name__ == '__main__':
    app.config.from_object(config['development'])
    app.run()