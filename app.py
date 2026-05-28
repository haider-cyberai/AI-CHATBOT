import streamlit as st
import pandas as pd
import os
from datetime import datetime

from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# PAGE CONFIG
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# LOAD AI MODEL
llm = OllamaLLM(model="mistral")

# SESSION MEMORY
if "chat_history" not in st.session_state:
    st.session_state.chat_history = ChatMessageHistory()

# PROMPT TEMPLATE
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="""
Previous conversation:
{chat_history}

User: {question}
AI:
"""
)

# CSV FILE SETUP
DATA_FOLDER = "data"
CSV_FILE = os.path.join(DATA_FOLDER, "customer.csv")

os.makedirs(DATA_FOLDER, exist_ok=True)

if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(columns=["Time", "Question", "AI_Response"])
    df.to_csv(CSV_FILE, index=False)

# SAVE QUERY FUNCTION
def save_query(question, response):

    new_data = pd.DataFrame([{
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Question": question,
        "AI_Response": response
    }])

    new_data.to_csv(
        CSV_FILE,
        mode="a",
        header=False,
        index=False
    )

# RUN AI CHAIN
def run_chain(question):

    chat_history_text = "\n".join([
        f"{msg.type.capitalize()}: {msg.content}"
        for msg in st.session_state.chat_history.messages
    ])

    response = llm.invoke(
        prompt.format(
            chat_history=chat_history_text,
            question=question
        )
    )

    st.session_state.chat_history.add_user_message(question)
    st.session_state.chat_history.add_ai_message(response)

    save_query(question, response)

    return response

# SIDEBAR
with st.sidebar:
    st.title("⚙️ Settings")

    if st.button("🗑 Clear Chat"):
        st.session_state.chat_history = ChatMessageHistory()
        st.success("Chat cleared!")

# MAIN UI
st.title("🤖 AI Chatbot")
st.caption("AI Assistant with Memory + Query Storage")

user_input = st.chat_input("Type your message...")

if user_input:

    with st.spinner("Thinking..."):
        try:
            response = run_chain(user_input)

            st.chat_message("user").write(user_input)
            st.chat_message("assistant").write(response)

        except Exception as e:
            st.error(f"Error: {e}")

# DISPLAY CHAT HISTORY
for msg in st.session_state.chat_history.messages:

    if msg.type == "human":
        st.chat_message("user").write(msg.content)

    elif msg.type == "ai":
        st.chat_message("assistant").write(msg.content)