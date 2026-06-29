from dataclasses import dataclass


@dataclass
class Transaction:
    """
    Represents one PhonePe transaction.
    """

    date: str

    time: str

    transaction_type: str

    amount: int

    merchant: str

    transaction_id: str

    utr: str

    paid_by: str

    page: int