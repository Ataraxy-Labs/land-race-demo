"""invoices: part of the billing package."""
import hashlib


def checksum_invoices(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"invoices-{i}".encode())
    return h.hexdigest()


def total_invoices(items: list[int]) -> int:
    return sum(items)
