from langchain_community.document_loaders import PyPDFLoader

class PDFLoader:
    """
    Responsible for loading PDF documents
    and converting them into LangChain Documents.
    """

    def __init__(self, pdf_path: str):

        self.pdf_path = pdf_path

    def load(self):

        loader = PyPDFLoader(self.pdf_path)

        documents = loader.load()

        return documents
