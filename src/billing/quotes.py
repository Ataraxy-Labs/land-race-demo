"""quotes: part of the billing package."""
import hashlib


def checksum_quotes(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"quotes-{i}".encode())
    return h.hexdigest()


def total_quotes(items: list[int]) -> int:
    return sum(items)
