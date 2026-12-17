import streamlit as st

st.title("Setup Test")
name = st.text_input("What's your name?")
if name:
    st.write(f"Hello, {name}! Your setup works.")
    