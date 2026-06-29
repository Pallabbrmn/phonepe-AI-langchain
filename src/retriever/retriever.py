from langchain_chroma import Chroma
from langchain_core.vectorstores import VectorStoreRetriever

from src.config.settings import (
    RETRIEVER_K,
    SEARCH_TYPE,
)


class RetrieverBuilder:
    """
    Creates a configured retriever
    from the vector database.
    """

    def __init__(
        self,
        vector_store: Chroma
    ):
        self.vector_store = vector_store

    def build(self) -> VectorStoreRetriever:

        retriever = self.vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": 4,
                "fetch_k": 20,
                "lambda_mult": 0.7
            }
        )

        return retriever