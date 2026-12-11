import os
from groq import Groq
from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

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

prompt_1 = PromptTemplate(
    template = 'write a joke about {topic}',
    input_variables = ['topic']
)

prompt_2 = PromptTemplate(
    template = 'Explain the following joke {text}',
    input_variables = ['text']
)

parser = StrOutputParser()

chain = RunnableSequence(prompt_1, llm, parser, prompt_2, llm, parser)

print(chain.invoke({'topic':'AI'}))