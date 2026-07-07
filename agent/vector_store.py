import os

from dotenv import load_dotenv
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone

from .embeddings import embeddings

load_dotenv()

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])

index = pc.Index(host=os.environ["PINECONE_INDEX_HOST"])

vector_store = PineconeVectorStore(index=index, embedding=embeddings)
