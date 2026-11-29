from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

from langchain_core.documents import Document

from src.infrastructure.config import ROOT_DIR


KNOWLEDGE_BASE_DIR = (
    ROOT_DIR / "data" / "knowledge_base"
)


def load_documents() -> list[Document]:

    if not KNOWLEDGE_BASE_DIR.is_dir():
        raise FileNotFoundError(
            f"Knowledge base not found: {KNOWLEDGE_BASE_DIR}"
        )

    documents = []

    files = sorted(
        KNOWLEDGE_BASE_DIR.glob("*.md")
    )

    for file_path in files:

        content = file_path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:
            continue

        source = file_path.relative_to(
            ROOT_DIR
        ).as_posix()

        document_id = str(
            uuid5(
                NAMESPACE_URL,
                f"staypilot:{source}"
            )
        )

        document = Document(
            id=document_id,
            page_content=content,
            metadata={
                "document_id": document_id,
                "source": source,
                "filename": file_path.name,
                "category": file_path.stem,
                "hotel": "Azure Bay Resort",
                "language": "en"
            }
        )

        documents.append(document)

    if not documents:
        raise ValueError(
            "No non-empty knowledge base documents found."
        )

    return documents

if __name__ == '__main__':
    p=load_documents()
    print(p)
