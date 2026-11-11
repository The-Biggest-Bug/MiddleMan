import sqlite3

conn = sqlite3.connect("MiddleManData.db")
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

#cursor.execute("""DROP TABLE patients""")
#cursor.execute("""DROP TABLE medications""")
#cursor.execute("""DROP TABLE users""")


cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id TEXT PRIMARY KEY,
        f_name TEXT,
        l_name TEXT,
        healthcare_center TEXT,
        department TEXT,
        username TEXT,
        password TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS insurance_providers(
        provider_id TEXT PRIMARY KEY,
        name TEXT,
        current_formulary_year INTEGER
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS insurance_plans(
        plan_id TEXT PRIMARY KEY,
        name TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS insurance_networks(
        network_id TEXT PRIMARY KEY,
        name TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS formularies(
        formulary_id TEXT PRIMARY KEY,
        name TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        patient_id TEXT PRIMARY KEY,
        f_name TEXT,
        l_name TEXT,
        age INTEGER,
        plan TEXT REFERENCES insurance_plans(plan_id),
        network TEXT REFERENCES insurance_networks(network_id),
        med_plan TEXT REFERENCES formularies(formulary_id),
        race TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS procedures(
        procedure_id TEXT PRIMARY KEY,
        name TEXT,
        covered_under_plan TEXT REFERENCES insurance_plans(plan_id),
        covered_under_network TEXT REFERENCES insurance_networks(network_id)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS medications(
        medication_id TEXT PRIMARY KEY,
        name TEXT,
        covered_under_form TEXT REFERENCES formularies(formulary_id)
    )
""")

conn.commit()
conn.close()