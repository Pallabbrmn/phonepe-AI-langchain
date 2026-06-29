from src.loaders.pdf_loader import PDFLoader

loader = PDFLoader("data/sample_phone.pdf")

documents = loader.load()

# print(type(documents))

# print(len(documents))

# print(type(documents[0]))

document = documents[0]
print(document)