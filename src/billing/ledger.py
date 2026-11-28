"""ledger: part of the billing package."""
import hashlib


def checksum_ledger(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"ledger-{i}".encode())
    return h.hexdigest()


def total_ledger(items: list[int]) -> int:
    return sum(items)
