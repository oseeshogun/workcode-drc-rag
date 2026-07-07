from langchain.tools import tool

from agent.vector_store import vector_store


@tool(response_format="content_and_artifact")
def retrieve_context(query: str):
    """Recherche sémantique dans le Code du travail de la RDC.

    Retourne les articles les plus pertinents pour un concept, un mot-clé
    ou une thématique (ex: 'congés payés', 'licenciement', 'grève').
    """
    retrieved_docs = vector_store.max_marginal_relevance_search(
        query, k=6, fetch_k=25, lambda_mult=0.6
    )

    def _article_number(doc):
        # Pinecone stores metadata numbers as floats (142.0)
        number = doc.metadata.get("article_number", "?")
        return int(number) if isinstance(number, float) else number

    serialized = "\n\n---\n\n".join(
        (
            f"[Article {_article_number(doc)}"
            f" — {doc.metadata.get('chapter') or doc.metadata.get('title') or 'Code du travail'}]\n"
            f"{doc.page_content}"
        )
        for doc in retrieved_docs
    )
    return serialized or "Aucun résultat pertinent trouvé.", retrieved_docs
