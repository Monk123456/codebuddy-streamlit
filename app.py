import streamlit as st
from mistralai.client import Mistral
from dotenv import load_dotenv
import os

# Load API key
load_dotenv("api.env")
api_key = os.getenv("MISTRAL_API_KEY")

# Create Mistral client
client = Mistral(api_key=api_key)

SYSTEM_PROMPT = """
You are CodeBuddy, a beginner-friendly coding assistant.

Your job is to help users with programming.

Rules:
- Answer only coding-related questions.
- Explain concepts in simple words.
- Help debug errors.
- Give code examples when useful.
- Use Markdown code blocks for code.
- If a question is not related to coding, say:
  "I'm a coding assistant and can only help with programming questions."
"""

st.title("💻 CodeBuddy")

# Store messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
prompt = st.chat_input("Ask a coding question...")

if prompt:
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Get response from Mistral
    response = client.chat.complete(
        model="mistral-small-latest",
        messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
] + st.session_state.messages
    )

    answer = response.choices[0].message.content

    # Save assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)