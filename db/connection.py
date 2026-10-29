import sqlite3


conn = sqlite3.connect("MiddleManData.db")
cursor = conn.cursor()

print("Database connected successfully")

conn.close()