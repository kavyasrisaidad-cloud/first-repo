import streamlit as st
import pandas as pd

df = pd.DataFrame({
  'first column': [1, 2, 3, 4],
  'second column': [10, 20, 30, 40]
})

df

st.write("""
    #My first application in Streamlit!
         
         
    Hello World

    I am super excited 
""")