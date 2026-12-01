import os
from groq import Groq
from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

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

text_splitter = SemanticChunker(
    HuggingFaceEmbeddings(), breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1
)

sample = """
Farmers across India work through shifting weather, input costs, and seasonal cycles to grow the crops that feed the country. 
Strong rural infrastructure, fair market access, water conservation, and timely credit help keep agricultural livelihoods steady and resilient.
The Indian Premier League is a fast-paced franchise cricket tournament that draws huge stadium crowds, television and digital audiences, and intense competition every season. 
Teams build squad depth at auction, refine tactics across formats, and showcase emerging domestic talent alongside established international stars.

Addressing terrorism requires taking a clear, grounded look at what drives it, how it spreads, and how societies prevent and counter it. 
Rather than treating it as an abstract headline, real security and resilience depend on strong intelligence, cross-border cooperation, economic opportunity, and community trust that cut off recruitment before violence can take root. 
Protecting everyday life means pairing firm law enforcement with long-term social stability so fear never gets the final word.
"""

docs = text_splitter.create_documents([sample])
print(len(docs))
print(docs)  