from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text =  """
from langchain_text_splitters import CharacterTextSplitter


class Student:
    def __init__(self, name: str, notes: str, chunk_size: int = 80, chunk_overlap: int = 10):
        self.name = name
        self.notes = notes
        self.splitter = CharacterTextSplitter(
            separator=" ",
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def get_note_chunks(self) -> list[str]:
        return self.splitter.split_text(self.notes)


if __name__ == "__main__":
    student = Student(
        name="Aarav",
        notes=(
            "CharacterTextSplitter splits text by a separator and keeps a small overlap "
            "between chunks so context is not lost at chunk boundaries."
        ),
        chunk_size=75,
        chunk_overlap=10,
    )

    print(f"Student: {student.name}")
    for i, chunk in enumerate(student.get_note_chunks(), 1):
        print(f"  {i}. {chunk}")

        """
        
# Initialize the splitter
splitter  = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size =300,
    chunk_overlap=0,
)

# Perform the spli
chunks = splitter.split_text(text)

print(len(chunks))
print(chunks[1])