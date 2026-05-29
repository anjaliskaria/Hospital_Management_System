import streamlit as st
import sqlite3 


conn = sqlite3.connect('hospital.db')
cursor=conn.cursor()


cursor.execute("""
               CREATE TABLE IF NOT EXISTS appointments(
                   APPOINTEMENT_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                   PATIENT_NAME TEXT NOT NULL,
                   DOCTOR_NAME TEXT NOT NULL,
                   APPOINTMENT_DATE TEXT,
                   STATUS TEXT
               )
               """)

conn.commit()

st.title('APPOINTMENT DETAILS')


patient_name=st.text_input("PATIENT NAME")
doctor_name=st.text_input("DOCTOR NAME")
appointment_date=st.date_input("APPOINTMENT DATE")

status=st.selectbox("APPOINTMENT STATUS",
                    ['SCHEDULED','COMEPLETED','CANCELLED'])


if st.button('Book Appointment'):
    cursor.execute("""
                   INSERT INTO appointments(
                       patient_name,
                       doctor_name,
                       appointment_date,
                       status
                   )VALUES(?,?,?,?)
                   
                   """,
                   (patient_name,
                    doctor_name,
                    str(appointment_date),
                    status))
    
    
    conn.commit()
    st.success('APPOINTMENT BOOKED SUCCESSFULLY')
    
    
st.subheader("APPOINTMENT RECORDS")

cursor.execute("SELECT * FROM appointments")
appointement_data=cursor.fetchall()

st.table(appointement_data)

conn.close()
    
    