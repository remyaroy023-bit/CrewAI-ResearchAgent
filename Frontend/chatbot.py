
import streamlit as st
import requests
import uuid

API_URL = "https://crewai-researchagent.onrender.com/research-topic/"

st.set_page_config(page_title="AI Research Agent")
st.title("AI Research Agent")

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Get user input
prompt = st.chat_input("Enter a research topic...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Researching..."):

                response = requests.post(
                    API_URL,
                    json={
                        "session_id": st.session_state.session_id,
                        "topic": prompt
                    }
                )

                response.raise_for_status()

                result = response.json()
                report = result["report"]

            st.markdown(report)

            st.session_state.messages.append({
                "role": "assistant",
                "content": report
            })

        except requests.RequestException as e:
            st.error(f"API request failed: {e}")
