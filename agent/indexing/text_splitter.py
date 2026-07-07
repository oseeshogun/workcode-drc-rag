from typing import Iterable, List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Articles average ~550 chars; only the rare very long article gets split,
# so almost every chunk is a whole article with its citation header.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2500,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""],
)


def split_documents(documents: Iterable[Document]) -> List[Document]:
    return text_splitter.split_documents(documents)
