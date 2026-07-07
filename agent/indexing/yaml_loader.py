from pathlib import Path
from typing import List

from langchain_core.documents import Document

from agent.agent_tools.work_code_functools import (
    _as_int,
    _find_article_location,
    _first_key,
    _suffix_number,
    load_data,
)

DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "agent_tools"
    / "work_code_functools"
    / "data.yaml"
)


def load_articles() -> List[Document]:
    """
    Build one Document per article from data.yaml, with a citation header
    and structural metadata (title/chapter/section).
    """
    data = load_data(DATA_PATH)
    documents: List[Document] = []

    for item in data.get("articles") or []:
        if not isinstance(item, dict) or not item:
            continue

        key = _first_key(item)  # e.g. "article_12"
        number = _as_int(_suffix_number(key))
        text = (item.get(key) or "").strip()
        if number is None or not text:
            continue

        location = _find_article_location(data, number)
        title = location.get("title")
        chapter = location.get("chapter")
        section = location.get("section")

        header = f"Article {number}"
        if title:
            header += f" — Titre {title['index']} : {title['name']}"
        if chapter:
            header += f" / Chapitre {chapter['index']} : {chapter['name']}"
        if section:
            header += f" / Section {section['index']} : {section['name']}"

        # Pinecone rejects null metadata values, so omit absent keys entirely
        metadata = {
            "article_number": number,
            "source": "code_du_travail_rdc",
        }
        if title:
            metadata["title"] = title["name"]
        if chapter:
            metadata["chapter"] = chapter["name"]
        if section:
            metadata["section"] = section["name"]

        documents.append(
            Document(
                page_content=f"{header}\n{text}",
                metadata=metadata,
            )
        )

    return documents
