from src.loaders.pdf_loader import PDFLoader

from src.parser.phonepe_parser import PhonePeTransactionParser

from src.embeddings.embedding_model import EmbeddingModel

from src.vectordb.chroma_db import ChromaVectorStore

loader = PDFLoader(
    "data/sample_phone.pdf"
)

pages = loader.load()

parser = PhonePeTransactionParser()

documents = parser.parse_documents(
    pages
)

print(
    f"Parsed {len(documents)} documents"
)

print(documents[0].page_content)

embedding_model = EmbeddingModel()

embeddings = embedding_model.get_embeddings()

vector_store = ChromaVectorStore(
    embeddings
)

db = vector_store.create_vector_store(
    documents
)

print(
    documents[0].metadata
)

collection = db._collection

print(
    collection.count()
)