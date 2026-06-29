from src.loaders.pdf_loader import PDFLoader
from src.splitter.splitter import DocumentSplitter
from src.embeddings.embedding_model import EmbeddingModel
from src.vectordb.chroma_db import ChromaVectorStore

loader = PDFLoader("data/sample_phone.pdf")

documents = loader.load()

splitter = DocumentSplitter()

chunks = splitter.split_documents(documents)

embedding = EmbeddingModel().get_embeddings()

vector_db = ChromaVectorStore(
    embedding
)

db = vector_db.create_vector_store(
    chunks
)

print(db)