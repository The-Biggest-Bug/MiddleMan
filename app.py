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
        #cursor = db.cursor()

        
        # Used AI to suggest new debugging strategies, resulting in the query below
        patient_results = db.execute("""
            SELECT 
                patients.patient_id,
                patients.f_name,
                patients.l_name,
                patients.age,
                patients.race,
                COALESCE(i.name, patients.plan) AS plan_name,
                COALESCE(n.name, patients.network) AS net_name,
                COALESCE(f.name, patients.med_plan) AS form_name
            FROM patients
            LEFT JOIN insurance_plans AS i 
                ON patients.plan = i.plan_id OR patients.plan = i.name
            LEFT JOIN insurance_networks AS n
                ON patients.network = n.network_id OR patients.network = n.name
            LEFT JOIN formularies AS f 
                ON patients.med_plan = f.formulary_id OR patients.med_plan = f.name
        """).fetchall()
        
        #patient_results = cursor.fetchall()
        print("ROWS SENT TO TEMPLATE:", str(patient_results))
        if patient_results is None:
            return render_template("error.html")
        
        return render_template("home.html", patient_results=patient_results, result=result) 

@app.route("/add-patient", methods=["GET", "POST"])
def add():
    if request.method == "GET":
        db = get_db()
        plan_list = db.execute("SELECT * FROM insurance_plans").fetchall()
        net_list = db.execute("SELECT * FROM insurance_networks").fetchall()
        form_list = db.execute("SELECT * FROM formularies").fetchall()

        return render_template("adding_patient.html", plan_list=plan_list, net_list=net_list, form_list=form_list, result=result)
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

            cursor.execute("SELECT * FROM patients WHERE concat(f_name, ' ', l_name) = ?",(chosen_name,))

            global patient
            patient = cursor.fetchone()

            global patient_first
            global patient_last
            patient_first = str(patient[1])
            patient_last = str(patient[2])

            
            
            return redirect(url_for("single"))

@app.route("/modify-authorization", methods=["GET", "POST"])
def auth_mod():
    if request.method == "GET":
        return render_template("authorization_mod.html", result=result)
    if request.method == "POST":   
        db = get_db()
        cursor = db.cursor()

        key = request.form.get("auth_key")

        cursor.execute("SELECT auth_key FROM users WHERE auth_key = ?", (key,))

        verify = cursor.fetchone()

        if str(verify) == key:
            return render_template("authorization_mod.html", result=result)
        else:
            return redirect(url_for("modify"))


@app.route("/add-authorization", methods=["GET", "POST"])
def auth_add():
    if request.method == "GET":
        return render_template("authorization_add.html", result=result)
    if request.method == "POST":   
        db = get_db()
        cursor = db.cursor()

        key = request.form.get("auth_key")

        cursor.execute("SELECT auth_key FROM users WHERE auth_key = ?", (key,))

        verify = cursor.fetchone()

        if str(verify) == key:
            return render_template("authorization_add.html", result=result)
        else:
            return redirect(url_for("add"))
        
@app.route("/delete-authorization", methods=["GET", "POST"])
def auth_delete():
    if request.method == "GET":
        return render_template("authorization_delete.html", result=result)
    if request.method == "POST":   
        db = get_db()
        cursor = db.cursor()

        key = request.form.get("auth_key")

        cursor.execute("SELECT auth_key FROM users WHERE auth_key = ?", (key,))

        verify = cursor.fetchone()

        if str(verify) == key:
            return render_template("authorization_delete.html", result=result)
        else:
            return redirect(url_for("delete"))

@app.route("/modify-single-patient", methods=["GET", "POST"])
def single():
    if request.method == "GET":
        db = get_db()
        plan_list = db.execute("SELECT * FROM insurance_plans").fetchall()
        net_list = db.execute("SELECT * FROM insurance_networks").fetchall()
        form_list = db.execute("SELECT * FROM formularies").fetchall()
        
        return render_template("single_patient_modify.html", plan_list=plan_list, net_list=net_list, form_list=form_list, patient=patient, result=result)

    if request.method == "POST":
        
        with sqlite3.connect(DATABASE) as conn:
            cursor = conn.cursor()

            patient_name = patient_first + " " + patient_last

            patient_fname = request.form.get("patient_fname")
            patient_lname = request.form.get("patient_lname")
            patient_age = request.form.get("patient_age")
            patient_planname = request.form.get("patient_planname")
            patient_netname = request.form.get("patient_netname")
            patient_formname = request.form.get("patient_formname")
            patient_race = request.form.get("patient_race")
            
            cursor.execute("UPDATE patients SET f_name = ?, l_name = ?, age = ?, plan = ?, network = ?, med_plan = ?, race = ? WHERE concat(f_name, ' ', l_name) = ?", (patient_fname, patient_lname, patient_age, patient_planname, patient_netname, patient_formname, patient_race, patient_name))

            conn.commit()

            return redirect(url_for("home")) 

@app.route("/delete-patient", methods=["GET", "POST"])
def delete():
    if request.method == "GET":
        db = get_db()
        cursor = db.cursor()
                        
        cursor.execute("""
            SELECT patient_id, f_name, l_name
            FROM patients;
        """)
        delete_list = cursor.fetchall()

        return render_template("delete_single_patient.html", delete_list=delete_list, result=result)
    if request.method == "POST":
         with sqlite3.connect(DATABASE) as conn:    
            cursor = conn.cursor()
                        
            chosen_id = request.form.get("delete_id")
        
            cursor.execute("DELETE FROM patients WHERE patient_id = ?",(chosen_id,))
            conn.commit()

            return redirect(url_for("home")) 


if __name__ == '__main__':
    app.run(debug=True)