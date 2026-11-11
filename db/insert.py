import sqlite3


conn = sqlite3.connect("./MiddleMan/db/MiddleManData.db")
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

#cursor.execute('''UPDATE users 
                #SET auth_key = 'test123' 
                #WHERE user_id = 'U1';''')

cursor.execute('''DELETE FROM users 
                WHERE user_id IS NULL;''')

conn.commit()
conn.close()

'''
cursor.execute(
    """
    INSERT INTO users (user_id, f_name, l_name, healthcare_center, department, username, password) VALUES
        ("U1", "Kyle", "Michaelson", "Erlanger North Hospital", "Primary Care", "k12345m", "ratsAEIOU00");
    """
)

cursor.execute(
    """
    INSERT INTO insurance_providers (provider_id, name, current_formulary_year) VALUES
        ("P1", "Blue Cross Blue Shield of Tennessee", 2026);
    """
)

cursor.execute(
    """
    INSERT INTO insurance_plans (plan_id, name) VALUES
        ("PL1", "ACA Bronze"),
        ("PL2", "ACA Silver"),
        ("PL3", "ACA Gold"),
        ("PL4", "BlueCare"),
        ("PL5", "Medicare Advantage"),
        ("PL6", "Medicare Supplement"),
        ("PL7", "BlueCare Tennessee"),
        ("PL8", "TennCareSelect"),
        ("PL9", "BlueCare Plus"),
        ("PL10", "CHOICES"),
        ("PL11", "FEP");
    """
)

cursor.execute("""

    INSERT INTO insurance_networks (network_id, name) VALUES
        ("N1", "Network P"),
        ("N2", "Network S"),
        ("N3", "Network L"),
        ("N4", "Network E"),
        ("N5", "BlueAdvantage"),
        ("N6", "BlueEssential"),
        ("N7", "BlueElite"),
        ("N8", "TennCareSelect"),
        ("N9", "CoverKids"),
        ("N10", "BlueCare Plus"),
        ("N11", "BlueCard");
    """
)

cursor.execute("""
    INSERT INTO formularies (formulary_id, name) VALUES
        ("F1", "Preferred"),
        ("F2", "Essential"),
        ("F3", "Essential Plus"),
        ("F4", "BlueAdvantage Diamond"),
        ("F5", "BlueAdvantage Garnet"),
        ("F6", "BlueAdvantage Ruby"),
        ("F7", "BlueAdvantage Sapphire"),
        ("F8", "BlueAdvantage Total Heart and Diabetes"),
        ("F9", "Control"),
        ("F10", "Choices"),
        ("F11", "BlueAdvantage Extra"),
        ("F12", "TennCare Determined"),
        ("F13", "BlueCare Plus"),
        ("F14", "BlueCare Plus Choice"),
        ("F15", "OptumRX");

""")

cursor.execute(
    """
    INSERT INTO patients (patient_id, f_name, l_name, age, plan, network, med_plan, race) VALUES
        ("PA1", "Fred", "Durst", 32, "PL2", "N2", "F1", "Pacific Islander"),
        ("PA2", "Cam", "Jenkins", 23, "PL11", "N11", "F3", "Black"),
        ("PA3", "Samantha", "Mitchell", 65, "PL5", "N2", "F6", "Caucasian"),
        ("PA4", "Linus", "Crocker", 70, "PL1", "N3", "F2", "Asian"),
        ("PA5", "Mac", "Aneise", 18, "PL4", "N9", "F15", "Native American"),
        ("PA6", "Macy", "McCoy", 46, "PL3", "N1", "F1", "Black");
    """
)

cursor.execute(
    """
    INSERT INTO procedures (procedure_id, name, covered_under_plan, covered_under_network) VALUES
        ("PR1", "Teledoc", "PL1", "N3"),
        ("PR2", "Ambulatory Service", "PL11", "N11"),
        ("PR3", "Fitness/Health Aid", "PL5", "N1"),
        ("PR4", "Diabetes Management", "PL2", "N2"), 
        ("PR5", "Immunizations", "PL4", "N9"),
        ("PR6", "Psychiatric Counseling", "PL3", "N1"),
        ("PR7", "Diabetes Management", "PL3", "N1");
    """ 
)

cursor.execute(
    """
    INSERT INTO medications (medication_id, name, covered_under_form) VALUES
        ("M1", "Guanfacine", "F1"),
        ("M2", "Montelukast Sodium", "F3"),
        ("M3", "Ciprofloxacin HCl", "F6"),
        ("M4", "Estradiol & Morethindrone Acetate", "F2");
    """ 
)

conn.commit()
conn.close()'''