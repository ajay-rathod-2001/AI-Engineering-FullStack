
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import PyPDFLoader

loader = DirectoryLoader(
    path="books",
    glob="*.pdf",
    loader_cls=PyPDFLoader  # type: ignore[arg-type]
)

docs = loader.lazy_load()

# print(len(docs))

# print(docs[0].page_content)

# print(docs[0].metadata)

for documnet in docs:
    print(documnet.metadata)