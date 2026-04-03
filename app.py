import streamlit as st
import google.generativeai as genai

# Page Config
st.set_page_config(page_title="Titan AI", page_icon="🤖")

# API Configuration (Render-er Environment Variable theke nibe)
import os
api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    if "chat" not in st.session_state:
        st.session_state.chat = model.start_chat(history=[])

    st.title("🤖 My Powerful AI")

    # Chat UI
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask me anything..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        response = st.session_state.chat.send_message(prompt)
        
        with st.chat_message("assistant"):
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
else:
    st.error("API Key paowa jayni! Render-e environment variable check korun.")
