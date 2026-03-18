import streamlit as st
import requests

def show():

    st.title("Signup")

    email = st.text_input("Enter Email")
    password = st.text_input("Enter Password", type="password")

    if st.button("Signup"):

        user_data = {
            "email": email,
            "password": password
        }

#         response = requests.post(
#     "http://127.0.0.1:8000/auth/signup",
#     params=user_data
# )       
        response=requests.post(
    "http://127.0.0.1:8000/auth/signup",
    json={"email": email, "password": password}
)

        if response.status_code == 200:
            st.success("User created successfully!")

        elif response.status_code == 400:
            st.error("User already exists")

        else:
            st.error(response.text)