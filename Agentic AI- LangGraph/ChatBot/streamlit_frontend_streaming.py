import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig

st.title('🤖 AI ChatBot 🤖')

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# Loading conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message["role"]):
        st.text(message["content"])
        st.markdown(message["content"])

user_input = st.chat_input("📝 Type Here?")

if user_input:

    # Display user message
    st.session_state['message_history'].append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.text(user_input)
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
    st.session_state['message_history'].append(
        {"role": "assistant", "content": ai_message}
    )