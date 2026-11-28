"""disputes: part of the billing package."""
import hashlib


def checksum_disputes(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"disputes-{i}".encode())
    return h.hexdigest()


def total_disputes(items: list[int]) -> int:
    return sum(items)
