from langchain_text_splitters import RecursiveCharacterTextSplitter

text =  """
         Artificial intelligence is reshaping how we work, learn, and solve everyday problems by turning raw data into practical insights and automated workflows. 
         Across software engineering, healthcare, finance, and public services, modern AI systems—from machine learning models to large language models and agentic 
         tools—help teams spot patterns faster, draft content, and handle repetitive tasks while leaving critical judgment, ethics, and accountability to humans.
         Used thoughtfully, AI acts less like a replacement for human ingenuity and more like a force multiplier
         that frees people to focus on creativity, strategy, and real-world impact
       """
# Initialize the splitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 0
)

# Perform the split

chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)