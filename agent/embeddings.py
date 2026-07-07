from dotenv import load_dotenv
from langchain_pinecone import PineconeEmbeddings

load_dotenv()

embeddings = PineconeEmbeddings(model="llama-text-embed-v2")
