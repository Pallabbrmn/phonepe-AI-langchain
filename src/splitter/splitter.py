from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentSplitter:
    """
    Splits Documents into
    smaller chunks.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def split_documents(
        self,
        documents: list[Document]
    ) -> list[Document]:

        chunks = self.splitter.split_documents(documents)

        print(f"Created {len(chunks)} chunks.")

        return chunks