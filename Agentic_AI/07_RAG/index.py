from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_path = Path(__file__).parent / "nodejs.pdf"

# Load this file in python program
loader = PyPDFLoader(file_path= pdf_path)
docs = loader.load()

# print(docs[12])

# print("Total pages", len(docs))
# print("Pdf loaded successfully")


# split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 100
)

chunks = text_splitter.split_documents(documents=docs)

# print("Total pages", len(docs))
# print("Total chunk", len(chunks))

# print(chunks[0])