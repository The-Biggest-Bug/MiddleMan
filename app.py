import sqlite3
from db.connection import conn
from flask import Flask, g, render_template, request, redirect, url_for
import json

app = Flask(__name__)

DATABASE = './MiddleMan/db/MiddleManData.db'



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
        with sqlite3.connect(DATABASE) as conn:
        
            #db = get_db()
            cursor = conn.cursor()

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

@app.route("/add-patient", methods=["GET", "POST"])
def add():
    if request.method == "GET":
        return render_template("adding_patient.html")
    if request.method == "POST":
        with sqlite3.connect(DATABASE) as conn:    
            #db = get_db()
            cursor = conn.cursor()

            patient_id = request.form.get("patient_id")
            patient_fname = request.form.get("patient_fname")
            patient_lname = request.form.get("patient_lname")
            patient_age = request.form.get("patient_age")
            patient_planname = request.form.get("patient_planname")
            patient_netname = request.form.get("patient_netname")
            patient_formname = request.form.get("patient_formname")
            patient_race = request.form.get("patient_race")

            cursor.execute("INSERT INTO patients (patient_id, f_name, l_name, age, plan, network, med_plan, race) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", (patient_id, patient_fname, patient_lname, patient_age, patient_planname, patient_netname, patient_formname, patient_race))

            conn.commit()

            return redirect(url_for("home"))

#ENTER IN THE URL_FOR() 15 LINES DOWN
@app.route("/modify-patient", methods=["GET", "POST"])
def modify():
    
    if request.method == "GET":    
        db = get_db()
        cursor = db.cursor()
                
        cursor.execute("""
                SELECT f_name, l_name
                FROM patients;
            """)
        global name_list
        name_list = cursor.fetchall()

        return render_template("modifying.html", name_list=name_list, result=result)

    if request.method == "POST":
        with sqlite3.connect(DATABASE) as conn:    
            #db = get_db()
            cursor = conn.cursor()
                
            chosen_name = request.form.get("names")

            cursor.execute("SELECT * FROM patients WHERE f_name || ' ' || l_name IS ?",(chosen_name,))

            global patient
            patient = cursor.fetchall()
            
            return redirect(url_for("auth"))

@app.route("/authorization", methods=["GET", "POST"])
def auth():
    if request.method == "GET":
        return render_template("authorization.html", result=result)
    if request.method == "POST":   
        db = get_db()
        cursor = db.cursor()

        key = request.form.get("auth_key")

        cursor.execute("SELECT auth_key FROM users WHERE auth_key = ?", (key,))

        verify = cursor.fetchone()

        if str(verify) == key:
            print("Unsuccessful Try")
            return render_template("authorization.html", result=result)
        else:
            return redirect(url_for("single"))
        


@app.route("/modify-single-patient", methods=["GET", "PUT"])
def single():
    if request.method == "GET":
        return render_template("single_patient_modify.html", patient=patient, result=result)

    if request.method == "PUT":
        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()

            patient_fname = request.form.get("patient_fname")
            patient_lname = request.form.get("patient_lname")
            patient_age = request.form.get("patient_age")
            patient_planname = request.form.get("patient_planname")
            patient_netname = request.form.get("patient_netname")
            patient_formname = request.form.get("patient_formname")
            patient_race = request.form.get("patient_race")
            
            cursor.execute("UPDATE users SET f_name = COALESCE(?, f_name), l_name = COALESCE(?, l_name), age = COALESCE(?, age), plan = COALESCE(?, plan), network = COALESCE(?, network), med_plan = COALESCE(?, med_plan), race = COALESCE(?, race) WHERE f_name || ' ' || l_name IS ?", (patient_fname, patient_lname, patient_age, patient_planname, patient_netname, patient_formname, patient_race, patient))

            conn.commit()

            return redirect(url_for("home")) 



if __name__ == '__main__':
    app.run(debug=True)