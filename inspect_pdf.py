from src.loaders.pdf_loader import PDFLoader

loader = PDFLoader("data/sample_phone.pdf")

documents = loader.load()

for page_no, doc in enumerate(documents):

    print("=" * 80)
    print(f"PAGE {page_no + 1}")
    print("=" * 80)

    print(doc.page_content)

    if page_no == 2:
        break