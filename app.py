
import streamlit as st
import asyncio
from src.gemini_agent import ask_restaurant_agent

st.set_page_config(
    page_title="Saffron Courtyard",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ Saffron Courtyard")
st.subheader("AI Restaurant Assistant")

st.write(
    "Welcome! I can help you with our menu, "
    "orders, reservations and complaints."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Customer input
question = st.chat_input("Ask me anything about our restaurant...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = asyncio.run(
                ask_restaurant_agent(question)
            )
            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
