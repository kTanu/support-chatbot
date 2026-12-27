import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

POLICY = """
Meals: up to Rs 500 per day.
Travel: economy class only.
Claims: submit within 30 days with receipts.
"""

st.title("Expense Helper")
question = st.chat_input("Ask about the expense policy")

if question:
    st.chat_message("user").write(question)
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"Answer only from this policy. If it isn't there, say you don't know.\n{POLICY}\nQuestion: {question}",
    )
    st.chat_message("assistant").write(response.text)
