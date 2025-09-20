# Gemini Chatbot

A simple generic chatbot built with LangChain, dotenv, Gemini API, and Streamlit.

## Features
- Loads API key from `.env`
- Uses LangChain to interact with Gemini API
- Streamlit UI for chatting

## Setup
1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Add your Gemini API key to `.env`:
   ```env
   GEMINI_API_KEY=your-gemini-api-key-here
   ```
3. Run the app:
   ```powershell
   streamlit run app.py
   ```
