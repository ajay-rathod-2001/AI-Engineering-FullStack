import os
from groq import Groq
from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel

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

prompt1= PromptTemplate(
    template = 'Generate a X post abot {topic}',
    input_variables = ['topic']
)

prompt2= PromptTemplate(
    template = 'Generate a Linkedin post abot {topic}',
    input_variables = ['topic']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'X': RunnableSequence(prompt1, llm, parser),
    'Linkedin': RunnableSequence(prompt2, llm, parser)
})

result=parallel_chain.invoke({'topic':'AI'})
print(result['X'])
print(result['Linkedin'])
