import streamlit as st
import requests

def show():
    st.title("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        data = {
            "email": email,
            "password": password
        }

        # ⭐ CHANGED 'params' to 'json'
        response = requests.post(
            "http://127.0.0.1:8000/auth/login",
            json=data
        )

        if response.status_code == 200:
            token = response.json()["access_token"]
            st.session_state["token"] = token
            st.success("Login successful!")
        else:
            st.error("Invalid credentials")