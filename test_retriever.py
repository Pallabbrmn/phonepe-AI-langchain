from src.loaders.pdf_loader import PDFLoader
from src.splitter.splitter import DocumentSplitter
from src.embeddings.embedding_model import EmbeddingModel
from src.vectordb.chroma_db import ChromaVectorStore
from src.retriever.retriever import RetrieverBuilder

loader = PDFLoader("data/sample_phone.pdf")
documents = loader.load()

splitter = DocumentSplitter()
chunks = splitter.split_documents(documents)

print("=" * 80)
print("CHUNK STATISTICS")

print("Total chunks:", len(chunks))

unique_chunks = set(chunk.page_content for chunk in chunks)

print("Unique chunks:", len(unique_chunks))
print("=" * 80)

embedding = EmbeddingModel().get_embeddings()

vector_store = ChromaVectorStore(
    embedding
).create_vector_store(chunks)

print("=" * 80)
print("VECTOR DATABASE")

collection = vector_store._collection

print("Vectors stored:", collection.count())

print("=" * 80)

retriever = RetrieverBuilder(
    vector_store
).build()

results = vector_store.similarity_search_with_score(
    "How much did I spend on TURFXCOMMUNITY?",
    k=4
)

print("=" * 80)
print("SIMILARITY SEARCH RESULTS")

for i, (doc, score) in enumerate(results):

    print("=" * 80)
    print(f"Result {i + 1}")

    print("Score:", score)

    print("Metadata:", doc.metadata)

    print(doc.page_content[:400])