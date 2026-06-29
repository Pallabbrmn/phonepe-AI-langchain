from src.loaders.pdf_loader import PDFLoader
from src.parser.phonepe_parser import PhonePeTransactionParser

loader = PDFLoader("data/sample_phone.pdf")
pages = loader.load()

parser = PhonePeTransactionParser()

documents = parser.parse_documents(pages)

print(f"\nTotal Parsed Transactions: {len(documents)}\n")

for i, doc in enumerate(documents[:5], start=1):

    print("=" * 80)
    print(f"Transaction {i}")
    print("=" * 80)

    print(doc.page_content)
    print()

    print(doc.metadata)
    print()