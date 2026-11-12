import sqlite3
from flask import Flask, g, render_template, request, redirect, url_for
import json

app = Flask(__name__)

DATABASE = './MiddleMan/db/MiddleManData.db'

global patient_results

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
        if users is None:
            return render_template("error.html")
        
        global result
        result = str(users[0])
        
        
            
        return redirect(url_for("home"))
    
    return render_template("login.html")

@app.route("/home", methods=["GET"])
def home():
    if request.method == "GET":
        db = get_db()
        cursor = db.cursor()

        cursor.execute("""
            SELECT p.patient_id, p.f_name, p.l_name, p.age, p.race, pl.name AS plan_name, n.name AS net_name, f.name AS form_name 
                FROM patients AS p
                JOIN insurance_plans AS pl 
                ON p.plan = pl.plan_id
                JOIN insurance_networks AS n 
                ON p.network = n.network_id
                JOIN formularies AS f 
                ON p.med_plan = f.formulary_id;
        """)

        patient_results = cursor.fetchall()

        if patient_results is None:
            return render_template("error.html")
    
        return render_template("home.html", patient_results=patient_results, result=result) 


if __name__ == '__main__':
    app.run(debug=True)