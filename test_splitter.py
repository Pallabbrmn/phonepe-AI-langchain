from src.loaders.pdf_loader import PDFLoader
from src.splitter.splitter import DocumentSplitter

loader = PDFLoader("data/sample_phone.pdf")

documents = loader.load()

splitter = DocumentSplitter()

chunks = splitter.split_documents(documents)

print(len(documents))

print(len(chunks))

print(chunks[0].page_content)

print(chunks[0].metadata)