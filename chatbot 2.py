import streamlit as st
import google.generativeai as genai

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="🤖"
)

# -------------------------------
# CONFIGURE GEMINI
# -------------------------------
genai.configure(
    api_key="AIzaSyDrpH0eWm1SQhfNGQT1foBPk4HI-6Cwdhs"
)

# -------------------------------
# SELECT A VALID MODEL
# -------------------------------
model = genai.GenerativeModel(model_name="models/gemini-2.5-flash")

# -------------------------------
# SESSION STATE
# -------------------------------
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------
# UI
# -------------------------------
st.title("🤖 Gemini Chatbot")
st.write("Ask anything — powered by Google Gemini")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Type your message...")

# -------------------------------
# CHAT LOGIC
# -------------------------------
if prompt:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gemini model response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.chat.send_message(prompt)
                reply = response.text
            except Exception as e:
                reply = f"❌ Error: {e}"
            st.markdown(reply)

    # Save assistant reply
    st.session_state.messages.append({"role": "assistant", "content": reply})

