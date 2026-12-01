from langchain_community.document_loaders import TextLoader
import os
from groq import Groq
from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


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

prompt =PromptTemplate(
    template = "write a summmary for the following poem - \n {poem}",
    input_variables = ['poem']
)

parser = StrOutputParser()


loader = TextLoader('cricket.txt', encoding='utf-8')

docs = loader.load()

print(type(docs))

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)

chain = prompt | llm | parser

print(chain.invoke({'poem':docs[0].page_content}))