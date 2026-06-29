from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


class PDFLoader:
    """Loads PDF files into LangChain Document objects."""

    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)

    def load(self) -> list[Document]:
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {self.pdf_path}")

        loader = PyPDFLoader(str(self.pdf_path))
        documents = loader.load()

        print(f"Loaded {len(documents)} page(s) from {self.pdf_path.name}")

        return documents