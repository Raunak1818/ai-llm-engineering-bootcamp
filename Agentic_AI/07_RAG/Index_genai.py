from dotenv import load_dotenv
import os
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore

# Load env variable
load_dotenv(
    dotenv_path= Path(__file__).parent / ".env",
    override= True
)

# check Gemini API key
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not fount in .env file")

print("GEMINI API key Loaded Successfully")

# Load PDF document
pdf_path = Path(__file__).parent / "nodejs1.pdf"
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

# print(docs[12])

print("Total pages", len(docs))
# print("Pdf loaded successfully")


# Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 100
)

chunks = text_splitter.split_documents(docs)

print(f"Total chunks : {len(chunks)}")


# Vector Embedding
embedding_model = GoogleGenerativeAIEmbeddings(
    model= "models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)   

# Store embeddings in Qdrant
vector_store = QdrantVectorStore.from_documents(
    documents= chunks,
    embedding= embedding_model,
    url = "http://localhost:6333",
    collection_name = "learning_rag_gemini",
    batch_size = 20
)

print("Document successfully indexed in Qdrant!")