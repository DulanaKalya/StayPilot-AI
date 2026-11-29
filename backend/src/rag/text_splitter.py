from uuid import uuid5, NAMESPACE_URL

from langchain_core.documents import Document

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter
)

from src.infrastructure.config import settings


def split_documents(
    documents: list[Document]
) -> list[Document]:

    # Stage 1: Structural chunking

    markdown_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "title"),
            ("##", "section"),
            ("###", "subsection")
        ],
        strip_headers=True
    )

    # Stage 2: Recursive chunking

    recursive_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.rag_chunk_size,
        chunk_overlap=settings.rag_chunk_overlap,
        length_function=len,
        separators=[
            "\n\n",
            "\n",
            " ",
            ""
        ]
    )

    all_chunks = []

    for document in documents:

        sections = markdown_splitter.split_text(
            document.page_content
        )

        chunk_index = 0

        for section in sections:

            # Preserve original document metadata
            # and add heading metadata.

            section.metadata = {
                **document.metadata,
                **section.metadata
            }

            chunks = recursive_splitter.split_documents(
                [section]
            )

            for chunk in chunks:

                chunk_id = str(
                    uuid5(
                        NAMESPACE_URL,
                        f"{document.id}:{chunk_index}"
                    )
                )

                # Preserve heading context in the
                # text that will be embedded.

                headings = [
                    chunk.metadata[key]
                    for key in [
                        "title",
                        "section",
                        "subsection"
                    ]
                    if key in chunk.metadata
                ]

                heading_context = " > ".join(headings)

                if heading_context:

                    chunk.page_content = (
                        heading_context
                        + "\n\n"
                        + chunk.page_content
                    )

                chunk.id = chunk_id

                chunk.metadata.update({
                    "chunk_id": chunk_id,
                    "chunk_index": chunk_index,
                    "chunk_length": len(
                        chunk.page_content
                    )
                })

                all_chunks.append(chunk)

                chunk_index += 1

    return all_chunks
