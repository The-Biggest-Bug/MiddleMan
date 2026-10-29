import sqlite3
from flask import Flask, g, render_template, request, redirect, url_for
import json

app = Flask(__name__)

DATABASE = './db/MiddleManData.db'

#opening database connection
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

#closing database connection
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        db = get_db()
        cursor = db.cursor()

        u_name = request.form.get("username")
        p_word = request.form.get("password")
        
        cursor.execute("SELECT username FROM users WHERE username = ? AND password = ?", (u_name, p_word))
        users = cursor.fetchone()
        #result = json.dumps(dict(users))
        result = str(users[0])
        
        if result is None:
            return render_template("login.html")
            
        return render_template("home.html", result=result)
    
    return render_template("login.html")

@app.route("/home", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("home.html")


if __name__ == '__main__':
    app.run(debug=True)