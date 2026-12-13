
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Nexora Salon AI",
    page_icon="💇",
    layout="centered"
)

# Salon information
SALON_NAME = "Your Salon Name"

# Main heading
st.title("Nexora Salon AI")
st.caption("Your salon's AI receptionist. Always ready for customers.")

st.divider()

# Sidebar
with st.sidebar:
    st.header("Salon Information")
    st.write("Salon:", SALON_NAME)
    st.write("Status: Prototype")
    st.write("AI Assistant: Coming soon")

# Welcome message
st.subheader(f"Welcome to {SALON_NAME}!")

st.write(
    "Hello! I'm your virtual salon receptionist. "
    "I will help answer questions and collect appointment requests."
)

st.info(
    "The AI assistant is not connected yet. "
    "We will connect it in the next development stages."
)

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_message = st.chat_input("Ask us about our salon...")

if user_message:
    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    with st.chat_message("user"):
        st.write(user_message)

    reply = (
        "Thanks for contacting us! "
        "Our AI receptionist will be connected soon."
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)
