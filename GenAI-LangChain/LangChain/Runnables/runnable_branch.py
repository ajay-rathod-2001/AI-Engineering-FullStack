import os
from groq import Groq
from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda, RunnableBranch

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
    template = "Write a detailde report on {topic}",
    input_variables = ['topic']
)

prompt_2  = PromptTemplate(
    template = "Summarize the following text \n {text}",
    input_variables = ['text']
    )

parser = StrOutputParser()

report_gen_chain = RunnableSequence(prompt_1, llm, parser)

branch_gen_chain = RunnableBranch(
    (lambda x: len(x.split()) > 300, RunnableSequence(prompt_2, llm, parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_gen_chain, branch_gen_chain) 

print(final_chain.invoke({'topic':'Russia vs Ukraine'}))