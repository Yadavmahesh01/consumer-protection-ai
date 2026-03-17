import streamlit as st 
import login, signup, chat
# page configutratiion
st.set_page_config("Cunsumer Rights Protection App")

st.sidebar.title("=")

page=st.sidebar.selectbox(
    "Go To",
    ["Login","SignUp","Chat"]
)

# Nevigation Logic
if page=="Login":
    st.title("Login Here..")
    login.show()
elif page=="SignUp":
    st.title("SignUp Here...")
    signup.show()
elif page=="Chat":
    st.title("AsK Questions Here")    
    chat.show()


# if page == "Login":
#     login.show()

# elif page == "Signup":
#     signup.show()

# elif page == "Chat":
#     chat.show()   


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

