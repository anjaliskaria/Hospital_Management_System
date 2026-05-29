import streamlit as st
import sqlite3
import numpy as np

conn=sqlite3.connect('hospital.db')
cursor=conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS billing(
                   bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
                   PATIENT_NAME TEXT,
                   CONSULTATION_FEE REAL,
                   MEDCINE_COST REAL,
                   ROOM_CHARGE REAL,
                   TOTAL_AMOUNT REAL
                   
               )
               """)

conn.commit()


st.title('BILLING DETAILS')

patient_name=st.text_input('PATIENT NAME')
consultation_fee=st.number_input('CONSULTATION FEE',0.0)
medicine_cost=st.number_input('MEDICINE COST',0.0)
room_charge=st.number_input('ROOM CHARGE',0.0)


charges=np.array([consultation_fee,medicine_cost,room_charge])
total_amount=np.sum(charges)

st.write(f'### TOTAL AMOUNT: {total_amount}')

if st.button('GENERATE BILL'):
    cursor.execute("""
                   INSERT INTO billing(
                       patient_name,
                       consultation_fee,
                       medicine_cost,
                       room_charge,
                       total_amount
                       )VALUES(?,?,?,?,?)""", (patient_name, consultation_fee, medicine_cost, room_charge, total_amount))
    
    conn.commit()
    st.success('BILL GENERATED SUCCESSFULLY')
    
st.subheader('BILLING RECORDS')

cursor.execute("SELECT * FROM BILLING")

billing_data = cursor.fetchall()
st.table(billing_data)

conn.close()
