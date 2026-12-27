import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

POLICY = """
Meals: up to Rs 500 per day.
Travel: economy class only.
Claims: submit within 30 days with receipts.
"""
INSTRUCTIONS = """
You are a friendly expense helper.
If the user greets you or says thanks, reply politely and offer help.
For other questions, answer only from the policy.
If the answer is not there, say you don't know.
"""

st.title("Expense Helper")
question = st.chat_input("Ask about the expense policy")

if question:
    st.chat_message("user").write(question)
    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=f"{INSTRUCTIONS}\nPolicy:\n{POLICY}\nQuestion: {question}",
        )
        st.chat_message("assistant").write(response.text)
    except Exception as e:
        st.error(f"Error: {e}")
