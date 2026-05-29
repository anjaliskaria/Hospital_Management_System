import sqlite3

conn=sqlite3.connect('hospital.db')
cursor=conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS patients(
                   patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                   NAME TEXT NOT NULL,
                   AGE INTEGER,
                   GENDER TEXT,
                   DISEASE TEXT
            
                   
               )
               
               """)

conn.commit()
conn.close()

print("DATABASE CREATED SUCCESSFULLY")


