"""currency: part of the billing package."""
import hashlib


def checksum_currency(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"currency-{i}".encode())
    return h.hexdigest()


def total_currency(items: list[int]) -> int:
    return sum(items)
