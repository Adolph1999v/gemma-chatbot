import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

# Pulls the API key from  .env file
load_dotenv()


# Configures the Streamlit app title, icon, and layout.
st.set_page_config(
    page_title="Gemma Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Using Gemma 3 27B IT via Google AI Studio for chatbot responses.
GEMMA_MODEL = "gemma-3-27b-it"


# Initializes the Google GenAI client using the API key and caches it with Streamlit for efficient reuse.
@st.cache_resource
def get_genai_client():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        st.error("GOOGLE_API_KEY not found. Please check your .env file.")
        st.stop()
    return genai.Client(api_key=api_key)

client = get_genai_client()


# Creates a chat session with built-in conversation memory and stores it in Streamlit session state.
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(model=GEMMA_MODEL)


if "messages" not in st.session_state:
    st.session_state.messages = []


#  UI — Header
st.title("🤖 Gemma Chatbot")
st.caption("Powered by Google's Gemma 3 (27B) via Google AI Studio")
st.divider()


# Shows previous chat messages as user and bot messages in chat format.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Creates the chat input box and runs only when the user submits a message.
if user_input := st.chat_input("Ask Gemma anything..."):
  
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Gemma is thinking..."):
            response = st.session_state.chat.send_message(user_input)
       
        reply = response.text
        
        st.markdown(reply)
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })


#  Clear chat button - clears chat messages and resets the chat session memory
if st.session_state.messages:
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        # Recreate the chat session so Gemma's memory resets too
        st.session_state.chat = client.chats.create(model=GEMMA_MODEL)
        st.rerun()
