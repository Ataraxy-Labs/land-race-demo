"""proration: part of the billing package."""
import hashlib


def checksum_proration(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"proration-{i}".encode())
    return h.hexdigest()


def total_proration(items: list[int]) -> int:
    return sum(items)
