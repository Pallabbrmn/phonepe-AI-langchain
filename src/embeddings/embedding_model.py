from langchain_huggingface import HuggingFaceEmbeddings
from src.config.settings import EMBEDDING_MODEL

class EmbeddingModel:
    """
    Creates embedding vectors
    for document chunks.
    """

    def __init__(self):

        self.embedding = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

    def get_embeddings(self):
        return self.embedding