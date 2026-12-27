
# ******************  OPENAI EMBEDDING FOR PAID *********************


# from dotenv import load_dotenv

# from pathlib import Path
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
# from langchain_qdrant import QdrantVectorStore

# load_dotenv()


# pdf_path = Path(__file__).parent / "nodejs.pdf"

# # Load this file in python program
# loader = PyPDFLoader(file_path= pdf_path)
# docs = loader.load()

# # print(docs[12])

# # print("Total pages", len(docs))
# # print("Pdf loaded successfully")


# # split the docs into smaller chunks
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size = 1000,
#     chunk_overlap = 100
# )

# chunks = text_splitter.split_documents(documents=docs)

# # print("Total pages", len(docs))
# # print("Total chunk", len(chunks))

# # print(chunks[0])


# # Vector Embedding
# embedding_model = OpenAIEmbeddings(
#     model= "text-embedding-3-large"
# )

# vector_store = QdrantVectorStore.from_documents(
#     documents= chunks,
#     embedding= embedding_model,
#     url = "http://localhost:6333",
#     collection_name = "learning_rag"
# )

# print("Indexing of document done...")










from dotenv import load_dotenv
import os

from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

# Load environment variables
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env file")

print("OpenAI API Key Loaded Successfully!")

# PDF file path
pdf_path = Path(__file__).parent / "nodejs.pdf"

# 1. Load PDF
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

print("Total pages:", len(docs))

# 2. Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(docs)

print("Total chunks:", len(chunks))

# 3. Create embedding model
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

# 4. Store embeddings in Qdrant
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

print("Indexing of document done!")
