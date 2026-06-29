from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from src.config.settings import (
    VECTOR_DB_PATH,
    COLLECTION_NAME,
)


class ChromaVectorStore:
    """
    Creates and manages
    a Chroma vector database.
    """

    def __init__(
        self,
        embedding_model: Embeddings
    ):
        self.embedding_model = embedding_model

    def create_vector_store(
        self,
        documents: list[Document]
    ) -> Chroma:

        vector_db = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            persist_directory=VECTOR_DB_PATH,
            collection_name=COLLECTION_NAME,
        )

        print(
            f"Stored {len(documents)} chunks "
            f"in Chroma database."
        )

        return vector_db