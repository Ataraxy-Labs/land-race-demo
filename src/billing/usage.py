"""usage: part of the billing package."""
import hashlib


def checksum_usage(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"usage-{i}".encode())
    return h.hexdigest()


def total_usage(items: list[int]) -> int:
    return sum(items)
