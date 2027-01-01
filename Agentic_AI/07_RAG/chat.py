from dotenv import load_dotenv
import os
from pathlib import Path

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

openai_client = OpenAI(
    api_key= api_key,
    base_url= "https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Load env variable
load_dotenv(
    dotenv_path= Path(__file__).parent / ".env",
    override= True
)
# Vector Embedding
embedding_model = GoogleGenerativeAIEmbeddings(
    model= "models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
) 

vector_db = QdrantVectorStore.from_existing_collection(
    embedding= embedding_model,
    url = "http://localhost:6333",
    collection_name = "learning_rag_gemini",
)

# Take user query
user_query = input("Ask somethings: ")

# Relevant chunks from the vector db
search_results = vector_db.similarity_search(query= user_query)


context = "\n\n\n".join([
    f"Page Context: {result.page_content}\n" 
    f"Page Number: {result.metadata.get('page', 'N/A')}\n"
    f"File Location: {result.metadata.get('source', 'N/A')}" 
    for result in search_results])


SYSTEM_PROMPT = f"""
you are a helpfull AI Assistant who answers user query based on the available context retrived from a PDF file along with page_contents and page number.

you should only ans the user based on the following context and navigate the user to open the right page number to know more.

Context:
{context}
"""

response = openai_client.chat.completions.create(
    model= "gemini-3.5-flash",
    messages= [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]
)

print(f"🤖: {response.choices[0].message.content}")