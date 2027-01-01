import os
from groq import Groq
from pathlib import Path
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_groq import ChatGroq
from IPython.display import display, Markdown
from typing import TypedDict, Literal, Annotated
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

# * Initialized the LLM
llm = ChatGroq(
                api_key=SecretStr(api_key),
                model="openai/gpt-oss-120b",
                temperature=0.7
                )


class ChatState(TypedDict):
    
    messages: Annotated[list[BaseMessage], add_messages]
    
def chat_node(state: ChatState):
    
    # take user query from state
    messages = state['messages']
    
    # send to llm
    response = llm.invoke(messages)
    
    #response store state
    return {'messages':[response]}

checkpointer = InMemorySaver()

graph = StateGraph(ChatState)

# add nodes
graph.add_node('chat_node', chat_node)

#add edges
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

#complie
chatbot = graph.compile(checkpointer=checkpointer)

