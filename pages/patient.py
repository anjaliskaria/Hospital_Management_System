import streamlit as st
import sqlite3

st.title('PATIENT DETAILS')

name = st.text_input('Patient Name')

age = st.number_input(
    'Patient Age',
    1,
    120
)

gender = st.selectbox(
    'Gender',
    ['MALE', 'FEMALE', 'OTHER']
)

disease = st.text_input('Disease')

if st.button('Add Patient'):

    conn = sqlite3.connect('hospital.db')

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients(
        NAME,
        AGE,
        GENDER,
        DISEASE
    )
    VALUES (?, ?, ?, ?)
    """,
    (
        name,
        age,
        gender,
        disease
    ))

    conn.commit()

    conn.close()

    st.success(
        'Patient details added successfully'
    )