import re

from langchain_core.documents import Document

from src.parser.transaction import Transaction


class PhonePeTransactionParser:
    """
    Parses PhonePe statement pages into
    one Transaction per LangChain Document.
    """

    MONTHS = (
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    )

    def _split_transactions(self, page_text: str) -> list[str]:
        """
        Split one page into transaction blocks.
        """

        # Remove everything before the first transaction
        match = re.search(
            r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)",
            page_text
        )

        if match:
            page_text = page_text[match.start():]

        lines = page_text.splitlines()

        transactions = []
        current_transaction = []

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # Stop reading once footer begins
            if line.startswith("Page "):
                break

            if any(line.startswith(month) for month in self.MONTHS):

                if current_transaction:
                    transactions.append("\n".join(current_transaction))

                current_transaction = [line]

            else:
                current_transaction.append(line)

        if current_transaction:
            transactions.append("\n".join(current_transaction))

        return transactions

    def _parse_transaction(
        self,
        transaction_text: str,
        page_number: int
    ) -> Transaction:

        date_match = re.search(
            r"[A-Z][a-z]{2}\s+\d{1,2},\s+\d{4}",
            transaction_text
        )

        date = date_match.group() if date_match else ""

        time_match = re.search(
            r"\d{2}:\d{2}\s(?:AM|PM)",
            transaction_text
        )

        time = time_match.group() if time_match else ""

        type_match = re.search(
            r"\b(DEBIT|CREDIT)\b",
            transaction_text
        )

        transaction_type = type_match.group() if type_match else ""

        amount_match = re.search(
            r"₹([\d,]+)",
            transaction_text
        )

        amount = 0

        if amount_match:
            amount = int(amount_match.group(1).replace(",", ""))

        merchant_match = re.search(
            r"(Paid to|Received from)\s+(.+)",
            transaction_text
        )

        merchant = ""

        if merchant_match:
            merchant = merchant_match.group(2).strip()

        transaction_id_match = re.search(
            r"Transaction ID\s+([A-Z0-9]+)",
            transaction_text
        )

        transaction_id = ""

        if transaction_id_match:
            transaction_id = transaction_id_match.group(1)

        utr_match = re.search(
            r"UTR No\.\s+(\d+)",
            transaction_text
        )

        utr = ""

        if utr_match:
            utr = utr_match.group(1)

        paid_by_match = re.search(
            r"Paid by\s+([X\d]+)",
            transaction_text
        )

        paid_by = ""

        if paid_by_match:
            paid_by = paid_by_match.group(1)

        return Transaction(
            date=date,
            time=time,
            transaction_type=transaction_type,
            amount=amount,
            merchant=merchant,
            transaction_id=transaction_id,
            utr=utr,
            paid_by=paid_by,
            page=page_number,
        )

    def parse_documents(
        self,
        pages: list[Document]
    ) -> list[Document]:
        """
        Convert PhonePe PDF pages into LangChain Documents.
        One transaction becomes one Document.
        """

        documents = []

        for page_number, page in enumerate(pages, start=1):

            transaction_blocks = self._split_transactions(
                page.page_content
            )

            for block in transaction_blocks:

                try:

                    transaction = self._parse_transaction(
                        block,
                        page_number
                    )

                    document = Document(

                        page_content=f"""
Merchant: {transaction.merchant}
Amount: ₹{transaction.amount}
Type: {transaction.transaction_type}
Date: {transaction.date}
Time: {transaction.time}
Transaction ID: {transaction.transaction_id}
UTR: {transaction.utr}
Paid By: {transaction.paid_by}
""".strip(),

                        metadata={
                            "merchant": transaction.merchant,
                            "amount": transaction.amount,
                            "type": transaction.transaction_type,
                            "date": transaction.date,
                            "time": transaction.time,
                            "transaction_id": transaction.transaction_id,
                            "utr": transaction.utr,
                            "page": transaction.page,
                        },
                    )

                    documents.append(document)

                except Exception as e:

                    print(
                        f"Failed to parse transaction on page "
                        f"{page_number}: {e}"
                    )

        return documents