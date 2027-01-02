
import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
import uuid

# *************************************** utility functions ***********************************

def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id  = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state["message_history"] = []
    
def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)

# *************************************** Session Setup ***************************************
# Initialize chat history
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []
    
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()
    
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = []
    
add_thread(st.session_state['thread_id'])
    
# *************************************** SideBar UI ******************************************
# Streamlit page title
st.sidebar.title("🤖 AI ChatBot 🤖")

if st.sidebar.button("New Chat"):
    reset_chat()

st.sidebar.header("My Conversations")

for thread_id in st.session_state['chat_threads']:
    st.sidebar.button(str(thread_id))

# *************************************** Main  UI ********************************************

# LangGraph configuration
CONFIG: RunnableConfig = {
    "configurable": {
        "thread_id": st.session_state['thread_id']
    }
}

# Display previous conversation history
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
user_input = st.chat_input("📝 Type Here?")

if user_input:

    # Save and display user message
    st.session_state["message_history"].append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Stream AI response
    with st.chat_message("assistant"):

        ai_message = st.write_stream(
            message_chunk.content
            for chunk in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode="messages",
                version="v2",
            )
            if chunk["type"] == "messages"
            for message_chunk, metadata in [chunk["data"]]
            if isinstance(message_chunk.content, str)
            and message_chunk.content
        )

    # Save AI response
    st.session_state["message_history"].append(
        {"role": "assistant", "content": ai_message}
    )
