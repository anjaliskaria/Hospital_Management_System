import streamlit as st
import sqlite3 

conn=sqlite3.connect('hospital.db')
cursor=conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS doctors(
                   doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                   NAME TEXT NOT NULL,
                   SPECIALIZATION TEXT ,
                   PHONE TEXT
                
               )
               
               """)

conn.commit()

st.title('DOCTOR DETAILS')

name=st.text_input('DOCTOR NAME')
specialization=st.text_input('SPECIALIZATION')
phone=st.text_input('PHONE NUMBER')


if st.button('NEW DOCTOR'):
    cursor.execute("INSERT INTO doctors(NAME,SPECIALIZATION,PHONE) VALUES(?,?,?)",
                   (name,specialization,phone))
    
    
    conn.commit()
    
    st.success('DOCTOR DETAILS ADDED SUCCESSFULLY')
    
    
st.subheader("DOCTOR RECORDX")

cursor.execute("select * from doctors")

doctors = cursor.fetchall()

st.table(doctors)

conn.close()
    
