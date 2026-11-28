"""receipts: part of the billing package."""
import hashlib


def checksum_receipts(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"receipts-{i}".encode())
    return h.hexdigest()


def total_receipts(items: list[int]) -> int:
    return sum(items)
