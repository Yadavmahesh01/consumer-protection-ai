import streamlit as st 
import requests
def show():
 response = requests.post(
    "http://127.0.0.1:8000/chat",
    json={"message": user_input},
    headers={
        "Authorization": f"Bearer {st.session_state['token']}"
    }
)

 if response.status_code == 200:
    reply = response.json()["response"]

    st.session_state["messages"].append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)

 else:
    st.error(response.text)