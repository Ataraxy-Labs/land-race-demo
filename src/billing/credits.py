"""credits: part of the billing package."""
import hashlib


def checksum_credits(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"credits-{i}".encode())
    return h.hexdigest()


def total_credits(items: list[int]) -> int:
    return sum(items)
