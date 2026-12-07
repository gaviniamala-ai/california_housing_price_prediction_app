import numpy as np
import streamlit as st
import joblib
model=joblib.load("california.joblib")
st.title("California App")
columns=model['columns']
input_list=[]
for i in columns:
    input=st.number_input(i)
    input_list.append(input)
if st.button('Predict'):
    st.success(f"The Median House value is {model['model'].predict([input_list])[0][0]}")