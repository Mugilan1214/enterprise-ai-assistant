import os
import streamlit as st
import requests


API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/ask"
)

st.set_page_config(
    page_title="Enterprise AI Assistant",
    page_icon="🤖"
)

st.title("Enterprise AI Knowledge Assistant")

st.caption("Ask questions about the employee handbook")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Get user input
question = st.chat_input("Ask your question...")


if question:

    # Display and store user message
    with st.chat_message("user"):
        st.markdown(question)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Communicate with FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]
                sources = result["sources"]

                if sources:
                    answer += "\n\n**Retrieved pages:** "
                    answer += ", ".join(map(str, sources))

            except requests.exceptions.ConnectionError:
                answer = "Unable to connect to the API server."

            except requests.exceptions.Timeout:
                answer = "The request timed out. Please try again."

            except requests.exceptions.RequestException:
                answer = "Something went wrong. Please try again."

        st.markdown(answer)

    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })