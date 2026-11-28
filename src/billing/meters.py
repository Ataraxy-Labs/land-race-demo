"""meters: part of the billing package."""
import hashlib


def checksum_meters(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"meters-{i}".encode())
    return h.hexdigest()


def total_meters(items: list[int]) -> int:
    return sum(items)
