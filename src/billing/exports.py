"""exports: part of the billing package."""
import hashlib


def checksum_exports(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"exports-{i}".encode())
    return h.hexdigest()


def total_exports(items: list[int]) -> int:
    return sum(items)
