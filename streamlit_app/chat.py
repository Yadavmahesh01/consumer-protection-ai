# import streamlit as st
# import requests

# def show():
#     st.title("Consumer Protection AI Assistant")

#     if "token" not in st.session_state:
#         st.warning("Please login first")
#         st.stop()

#     if "messages" not in st.session_state:
#         st.session_state["messages"] =[]

#     for message in st.session_state["messages"]:
#         with st.chat_message(message["role"]):
#             st.write(message["content"])

#     user_input = st.chat_input("Ask something...")

#     if user_input:
#         st.session_state["messages"].append(
#             {"role": "user", "content": user_input}
#         )

#         headers = {
#             "Authorization": f"Bearer {st.session_state['token']}"
#         }

#         response = requests.post(
#             "http://127.0.0.1:8000/chat",
#             json={"message": user_input},
#             headers=headers
#         )

#         # ⭐ FIX: Indent this block so it belongs to 'if user_input:'
#         if response.status_code == 200:
#             reply = response.json()["response"]
#             st.session_state["messages"].append(
#                 {"role": "assistant", "content": reply}
#             )

#             with st.chat_message("assistant"):
#                 st.write(reply)
#         else:
#             st.error(f"Error: {response.text}")

import streamlit as st
import requests

def show():
    st.title("Consumer Protection AI Assistant")

    if "token" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    if "messages" not in st.session_state:
        st.session_state["messages"] =[]

    # Draw history of messages
    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_input = st.chat_input("Ask something...")

    if user_input:
        # 1. SAVE AND DRAW THE USER'S QUESTION IMMEDIATELY
        st.session_state["messages"].append(
            {"role": "user", "content": user_input}
        )
        with st.chat_message("user"):
            st.write(user_input)

        headers = {
            "Authorization": f"Bearer {st.session_state['token']}"
        }

        # 2. SHOW A LOADING SPINNER WHILE FETCHING DATA
        with st.spinner("Fetching data from sources..."):
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"message": user_input},
                headers=headers
            )

        # 3. DRAW THE ASSISTANT'S REPLY
        if response.status_code == 200:
            reply = response.json()["response"]

            st.session_state["messages"].append(
                {"role": "assistant", "content": reply}
            )

            with st.chat_message("assistant"):
                st.write(reply)
        else:
            st.error(f"Error: {response.text}")