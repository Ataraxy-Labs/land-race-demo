"""dunning: part of the billing package."""
import hashlib


def checksum_dunning(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"dunning-{i}".encode())
    return h.hexdigest()


def total_dunning(items: list[int]) -> int:
    return sum(items)
