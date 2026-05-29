import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.title('HOSPITAL DATA ANALYTICS DASHBOARD')

conn=sqlite3.connect('hospital.db')

df=pd.read_sql_query("select * from patients",conn)


st.subheader('PATINETS DATA')
st.dataframe(df)


if not df.empty:
    st.subheader("Disease Distribution")
    disease_count =df['DISEASE'].value_counts()
    
    fig,ax = plt.subplots()
    
    disease_count.plot(kind='bar',ax=ax)
    plt.xlabel('Disease')
    plt.ylabel('Count')
    st.pyplot(fig)
    
else:
    st.warning('No patient data available to display analysis')
    
    
conn.close()
    