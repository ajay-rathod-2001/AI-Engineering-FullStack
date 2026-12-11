from langchain_community.document_loaders import WebBaseLoader, TextLoader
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
    template = " Answer the following question \n {question} from the following text - \n {text}",
    input_variables = ['question', 'text']
)

parser = StrOutputParser()

url = "https://www.flipkart.com/sti-men-solid-casual-khaki-shirt/p/itmdcb3631a2c514?pid=SHTHJTWKSK4TRG4N&lid=LSTSHTHJTWKSK4TRG4NPHS3DL&hl_lid=&marketplace=FLIPKART&fm=eyJ3dHAiOiJwbXVfdjMiLCJwcnB0IjoiaHAiLCJtaWQiOiJjb250aW51dW0vaHAifQ%3D%3D&ctx=eyJkZWxpdmVyZWRCeSI6IiIsImRpc3BsYXlQcmljZSI6IjU1MiJ9&pageUID=1795661828243"

loader = WebBaseLoader(url)

docs= loader.load()

chain = prompt | llm | parser

print(chain.invoke({"question":"what is the product that we are taking about?", "text":docs[0].page_content})
)
# print(len(docs))

# print(docs[0].page_content)