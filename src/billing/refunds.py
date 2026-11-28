"""refunds: part of the billing package."""
import hashlib


def checksum_refunds(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"refunds-{i}".encode())
    return h.hexdigest()


def total_refunds(items: list[int]) -> int:
    return sum(items)
