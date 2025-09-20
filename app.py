import os
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini LLM via LangChain
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    max_tokens=1024,
    api_key=GEMINI_API_KEY
)

st.title("💬 Gemini Healthcare Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display past messages
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box (like ChatGPT)
if prompt := st.chat_input("Type your message..."):
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state["messages"].append({"role": "user", "content": prompt})

    # Add metaprompt
    metaprompt = (
        "You are a healthcare assistant chatbot. "
        "Provide clear, accurate, and empathetic responses to health-related questions. "
        "Diagnose or prescribe medication. "
        "Encourage users to consult qualified healthcare professionals for medical advice. "
        "Summarize your responses when appropriate. "
        "If a question is outside your scope, politely inform the user.\n\n"
    )

    # Send to Gemini
    response = llm([HumanMessage(content=metaprompt + prompt)])

    # Show bot response
    with st.chat_message("assistant"):
        st.markdown(response.content)
    st.session_state["messages"].append({"role": "assistant", "content": response.content})
