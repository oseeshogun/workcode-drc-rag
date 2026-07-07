from pinecone.exceptions import NotFoundException

from agent.vector_store import index, vector_store

from .text_splitter import split_documents
from .yaml_loader import load_articles


def index_documents():
    docs = load_articles()
    all_splits = split_documents(docs)
    # Clear previous corpus so reindexing never accumulates duplicates
    try:
        index.delete(delete_all=True)
    except NotFoundException:
        # Pinecone returns 404 when the namespace is already empty
        pass
    vector_store.add_documents(documents=all_splits)
