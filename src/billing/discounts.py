"""discounts: part of the billing package."""
import hashlib


def checksum_discounts(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"discounts-{i}".encode())
    return h.hexdigest()


def total_discounts(items: list[int]) -> int:
    return sum(items)
