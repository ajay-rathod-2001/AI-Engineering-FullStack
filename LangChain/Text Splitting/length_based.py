from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


loader =  PyPDFLoader('Practical Machine Learning with Pythonp.pdf')

docs= loader.load()

# text =  """
#         Artificial intelligence is reshaping how we work, learn, and solve everyday problems by turning raw data into practical insights and automated workflows. 
#         Across software engineering, healthcare, finance, and public services, modern AI systems—from machine learning models to large language models and agentic 
#         tools—help teams spot patterns faster, draft content, and handle repetitive tasks while leaving critical judgment, ethics, and accountability to humans.
#         Used thoughtfully, AI acts less like a replacement for human ingenuity and more like a force multiplier
#         that frees people to focus on creativity, strategy, and real-world impact
#         """

splitter = CharacterTextSplitter(
        chunk_size = 200,
        chunk_overlap = 0,
        separator=''
        )

result = splitter.split_documents(docs)

print(result[0].page_content)