from src.embeddings.embedding_model import EmbeddingModel

embedding_model = EmbeddingModel()

embedding = embedding_model.get_embeddings()

vector = embedding.embed_query(
    "Amazon payment of 500 rupees"
)

print(type(vector))

print(len(vector))

print(vector[:10])